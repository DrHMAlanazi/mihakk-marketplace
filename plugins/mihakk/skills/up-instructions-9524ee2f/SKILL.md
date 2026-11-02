---
name: up-instructions-9524ee2f
description: استخدم عند استدعاء مِحك أو طلب تحليل متكامل أو مجلس مراجعة لقضية أمام
  ديوان المظالم السعودي؛ يوجه إلى المهارات اللازمة ويحفظ حدود الاختصاص.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-instructions-9524ee2f
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: "instructions"
description: "استخدم عند استدعاء مِحك أو طلب تحليل متكامل أو مجلس مراجعة لقضية أمام ديوان المظالم السعودي؛ يوجه إلى المهارات اللازمة ويحفظ حدود الاختصاص."
---

# إدارة مجلس مراجعة مِحك

اقرأ [البروتوكول المشترك](references/council-protocol.md) وطبقه قبل هذه المهمة؛ يضبط النطاق السعودي والمصادر والمواعيد والخصوصية وحدود التنفيذ.

## المدخلات

طلب المستخدم، ما توفر من ملف القضية، المرحلة والمهلة المحتملة، والقدرات الفعلية في البيئة.

## سير العمل

1. ابدأ بقراءة البروتوكول المشترك. أجب مباشرة عن السؤال المحدود، ولا تستدع جميع المهارات لمجرد توافرها.
2. نفّذ سبع وظائف بحسب الحاجة: مقرر الملف؛ باحث الاختصاص والقبول؛ باحث الأنظمة والسوابق؛ محلل الموضوع؛ مدقق الإسناد؛ المراجع المعارض؛ الصائغ والمراجع النهائي. تعمل متتابعة في هذا السياق ما لم يشغل النظام وكلاء فعلية مأذونة؛ لا تختلق أسماء مراجعين أو نتائج مستقلة.
3. مرر بين الوظائف سجلًا موحدًا للوقائع والمسائل والمصادر والمجهولات. ابدأ بـ intake-jurisdiction، ثم procedural-deadlines عند وجود ميعاد، ثم مهارات الموضوع المحدد.
4. استخدم document-intake وchronology-evidence للملف؛ source-validity وprecedent-research للبحث؛ citation-audit قبل تثبيت النتائج؛ adversarial-review قبل المسودة النهائية.
5. وجّه دعاوى الوظيفة إلى public-employment والصحية إلى healthcare-employment، والجزاء إلى disciplinary-review، والعقد إلى public-contracts، والضرر إلى compensation-quantification، والعاجل إلى urgent-relief.
6. وجّه الصياغة إلى legal-memo أو pleadings-replies، والطعن إلى appeal-review، والتنفيذ إلى enforcement. استعمل settlement-review وhearing-preparation وdocument-production عند الطلب.
7. توقف عن الجزم في المسألة التي فقدت سندًا حاسمًا، مع مواصلة ما يمكن إنجازه. سجّل اختلاف زوايا المراجعة وأساس الترجيح، ولا تصفه تصويتًا قضائيًا أو حكمًا.

## المخرج

خلاصة، بطاقة نطاق، نتيجة القبول المشروطة، تحليل المسائل، جدول الأدلة والأسانيد، أقوى الاعتراضات، مسودة عند الطلب، وقائمة ما يلزم استكماله.

## حد الاعتماد

ميّز النتيجة المدعومة من المشروطة وغير المتحققة. لا تحول نقص المصدر أو الوثيقة إلى واقعة محسومة، وقدم فقط الأسئلة التي تغير النتيجة.
