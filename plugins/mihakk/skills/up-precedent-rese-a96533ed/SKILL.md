---
name: up-precedent-rese-a96533ed
description: استخدم عند طلب حكم مشابه أو مبدأ قضائي إداري أو مقارنة سوابق أو سند قضائي
  لمسألة أمام ديوان المظالم.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-precedent-rese-a96533ed
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: "precedent-research"
description: "استخدم عند طلب حكم مشابه أو مبدأ قضائي إداري أو مقارنة سوابق أو سند قضائي لمسألة أمام ديوان المظالم."
---

# بحث سوابق ديوان المظالم

اقرأ [البروتوكول المشترك](../instructions/references/council-protocol.md) وطبقه قبل هذه المهمة؛ يضبط النطاق السعودي والمصادر والمواعيد والخصوصية وحدود التنفيذ.

## المدخلات

المسألة الدقيقة والتكييف وزمن الواقعة والنص المعمول به والوقائع الفارقة والمصادر المتاحة.

## سير العمل

1. ابدأ بالنص النظامي ثم صغ استعلامات عربية للمسألة ومترادفاتها والاستثناء والدفع المعاكس؛ سجل ما بحثته فعليًا.
2. تحقق من جهة الحكم والدائرة والدرجة والرقم والتاريخ والمصدر وسلسلة الاعتراض إن توفرت. لا تخلط بوابة وزارة العدل بقضاء الديوان.
3. اقرأ الوقائع والطلبات والأسباب والمنطوق، وحدد النص الذي يستند إليه الاستنتاج وصفحتي الطباعة وPDF. عنوان الفهرس لا يكفي.
4. قارن عناصر التشابه والاختلاف والنص والزمن والمرحلة؛ بيّن إن كان الحكم تاريخيًا أو تجاريًا/جزائيًا خارج النطاق الحالي بدل اعتماده تلقائيًا.
5. ابحث عن نتيجة مخالفة أو قيد أو تعديل لاحق، وميّز عدم العثور عن عدم الوجود. لا تدع استقرار القضاء أو الإلزام بلا سند يثبت ذلك.

## المخرج

بطاقات أحكام قابلة للتتبع، جدول مقارنة بالواقعة، أسانيد مؤيدة ومعارضة، وحدود التغطية والنتيجة المشروطة.

## حد الاعتماد

ميّز النتيجة المدعومة من المشروطة وغير المتحققة. لا تحول نقص المصدر أو الوثيقة إلى واقعة محسومة، وقدم فقط الأسئلة التي تغير النتيجة.
