from __future__ import annotations

import re
import json
from contextlib import contextmanager
import sqlite3
import unicodedata
from pathlib import Path

def _packaged_pdf(source_path):
    root=Path(__file__).resolve().parents[3]
    if not (root/"resources/library.sqlite3").exists():return None
    from prepare_library import resolve_resource
    return str(resolve_resource("skills/precedent-research/"+source_path))


ARABIC_DIACRITICS = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")
TOKEN_RE = re.compile(r"[^\W_]+", re.UNICODE)
STOPWORDS = {
    "في", "من", "على", "الى", "إلى", "عن", "هل", "ما", "متى", "كيف", "او", "أو",
    "كان", "كانت", "يكون", "تكون", "هو", "هي", "هذا", "هذه", "ذلك", "تلك", "مع",
    "دعوى", "الدعوى", "قضية", "القضية", "حكم", "الحكم", "رقم", "عام", "لعام",
}


def normalize_arabic(text: str) -> str:
    text = unicodedata.normalize("NFKC", text or "")
    text = ARABIC_DIACRITICS.sub("", text).replace("ـ", "")
    text = text.translate(str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ؤ": "و", "ئ": "ي"}))
    return re.sub(r"\s+", " ", text).strip().lower()


NORMALIZED_STOPWORDS = {normalize_arabic(word) for word in STOPWORDS}


def query_tokens(query: str) -> list[str]:
    tokens = [t for t in TOKEN_RE.findall(normalize_arabic(query)) if len(t) > 1]
    useful = [t for t in tokens if t not in NORMALIZED_STOPWORDS]
    return useful or tokens


def _fts_query(tokens: list[str]) -> str:
    safe = [t.replace('"', '""') for t in tokens[:16]]
    return " OR ".join(f'"{t}"*' for t in safe)


def _exact_excerpt(text: str, tokens: list[str], radius: int = 2) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    candidates = [idx for idx, line in enumerate(lines) if len(line) >= 4]
    if not candidates:
        return ""
    norm_tokens = set(tokens)
    best_idx, best_score = candidates[0], -1
    for idx in candidates:
        line = lines[idx]
        line_tokens = set(query_tokens(line))
        score = len(norm_tokens & line_tokens)
        if score > best_score:
            best_idx, best_score = idx, score
    start, end = max(0, best_idx - radius), min(len(lines), best_idx + radius + 1)
    while start < best_idx and len(lines[start]) < 4:
        start += 1
    while end > best_idx + 1 and len(lines[end - 1]) < 4:
        end -= 1
    return "\n".join(lines[start:end])


class PrecedentIndex:
    def __init__(self, database_path: str | Path):
        self.database_path = Path(database_path)

    def _reading_notes(self, file_id: str, sha256: str) -> list[dict]:
        path = self.database_path.parent / 'source-reading-notes.json'
        if not path.exists():
            return []
        data = json.loads(path.read_text(encoding='utf-8'))
        item = data.get('documents', {}).get(file_id)
        # An editorial note only applies to the exact original that was inspected.
        if not item or item.get('sha256') != sha256:
            return []
        return item.get('notes', [])

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.database_path.resolve().as_uri() + '?mode=ro', uri=True)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        tokens = query_tokens(query)
        if not tokens:
            return []
        # This is a transparent search synonym, not a conclusion about admissibility.
        # Common questions describe missing a grievance without using the index term.
        normalized_query = normalize_arabic(query)
        missing_grievance = re.search(
            r"(?:دون|بدون|عدم|قبل)\s+(?:تقديم\s+)?(?:ال)?تظلم|لم\s+اتظلم",
            normalized_query,
        )
        expanded_terms = []
        if missing_grievance and "الوجوبي" not in tokens:
            tokens.append("الوجوبي")
            expanded_terms.append("الوجوبي")
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT p.page_id, p.file_id, p.page_number, p.text, p.arabic_ratio,
                       d.title, d.source_path, d.relative_path, d.sha256,
                       d.extraction_method, bm25(page_fts, 0.0, 0.0, 8.0, 1.0) AS bm25_rank
                FROM page_fts
                JOIN pages p ON p.page_id = page_fts.page_id
                JOIN documents d ON d.file_id = p.file_id
                WHERE page_fts MATCH ?
                ORDER BY bm25_rank
                LIMIT 100
                """,
                (_fts_query(tokens),),
            ).fetchall()

        seen_docs: set[str] = set()
        ranked: list[dict] = []
        token_set = set(tokens)
        for position, row in enumerate(rows, start=1):
            if row["file_id"] in seen_docs:
                continue
            title_tokens = set(query_tokens(row["title"]))
            body_tokens = set(query_tokens(row["text"]))
            title_overlap = len(token_set & title_tokens) / max(1, len(token_set))
            body_overlap = len(token_set & body_tokens) / max(1, len(token_set))
            retrieval_score = round(0.55 * (1 / position) + 0.30 * title_overlap + 0.15 * body_overlap, 6)
            ranked.append({
                "result_id": row["page_id"],
                "query_expansions": expanded_terms,
                "file_id": row["file_id"],
                "title": row["title"],
                "page": row["page_number"],
                "excerpt": _exact_excerpt(row["text"], tokens),
                "source_path": row["source_path"],
                "relative_path": row["relative_path"],
                "sha256": row["sha256"],
                "source_locator": f"page:{row['page_number']}",
                "extraction_method": row["extraction_method"],
                "arabic_ratio": row["arabic_ratio"],
                "retrieval_score": retrieval_score,
                "bm25_rank": row["bm25_rank"],
            })
            seen_docs.add(row["file_id"])
        ranked.sort(key=lambda item: (-item["retrieval_score"], item["bm25_rank"], item["file_id"]))
        results=ranked[: max(1, min(int(top_k), 20))]
        for item in results:
            item['reading_notes'] = self._reading_notes(item['file_id'], item['sha256'])
            item['full_document_command'] = ['--document', item['file_id']]
            resolved=_packaged_pdf(item["source_path"])
            if resolved:item["materialized_source_path"]=resolved
        return results

    def get_page(self, result_id: str) -> dict | None:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT p.page_id, p.file_id, p.page_number, p.text, p.arabic_ratio,
                       d.title, d.source_path, d.relative_path, d.sha256, d.extraction_method
                FROM pages p JOIN documents d ON d.file_id = p.file_id
                WHERE p.page_id = ?
                """,
                (result_id,),
            ).fetchone()
        if row is None:
            return None
        result=dict(row)
        result['reading_notes'] = self._reading_notes(result['file_id'], result['sha256'])
        resolved=_packaged_pdf(result["source_path"])
        if resolved:result["materialized_source_path"]=resolved
        return result

    def get_document(self, file_id: str) -> dict | None:
        """Return every page in file order, without collapsing appellate stages."""
        with self._connect() as conn:
            doc = conn.execute(
                'SELECT file_id,title,source_path,relative_path,sha256,extraction_method FROM documents WHERE file_id=?',
                (file_id,),
            ).fetchone()
            if doc is None:
                return None
            pages = conn.execute(
                'SELECT page_id,page_number,text,arabic_ratio FROM pages WHERE file_id=? ORDER BY page_number',
                (file_id,),
            ).fetchall()
        result = dict(doc)
        result['pages'] = [dict(page) for page in pages]
        result['page_count'] = len(pages)
        result['reading_notes'] = self._reading_notes(file_id, result['sha256'])
        resolved = _packaged_pdf(result['source_path'])
        if resolved:
            result['materialized_source_path'] = resolved
        return result

