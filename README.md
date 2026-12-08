# مكتبة exdata للغة APL

مكتبة exdata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `exdata`.

## التثبيت

```
عمار مكتبة تحميل exdata
```

أو من داخل مشروعك:

```apl
استورد exdata
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `exdata`، فلازم تكون متسطبة:

```
pip install exdata
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 21، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسداتا_ستروكت_افتراضي` | `exdata.struct.Default` | دالة |
| `يكسداتا_ستروكت_حجم` | `exdata.struct.Size` | دالة |
| `يكسداتا_ستروكت_حجم_امسح_وفسيت` | `exdata.struct.Size.clear_offset` | دالة |
| `يكسداتا_ستروكت_رو` | `exdata.struct.Row` | دالة |
| `يكسداتا_ستروكت_رو_حجم` | `exdata.struct.Row.size` | دالة |
| `يكسداتا_ستروكت_ريتش_قيمة` | `exdata.struct.RichValue` | دالة |
| `يكسداتا_ستروكت_سيل` | `exdata.struct.Cell` | دالة |
| `يكسداتا_ستروكت_سيل_حجم` | `exdata.struct.Cell.size` | دالة |
| `يكسداتا_ستروكت_شيت` | `exdata.struct.Sheet` | دالة |
| `يكسداتا_ستروكت_فورمات` | `exdata.struct.Format` | دالة |
| `يكسداتا_ستروكت_كولومن` | `exdata.struct.Column` | دالة |
| `يكسداتا_ستروكت_كولومن_حجم` | `exdata.struct.Column.size` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير` | `exdata.exporter.XlsxExporter` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_رو` | `exdata.exporter.XlsxExporter.write_row` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_ريتش` | `exdata.exporter.XlsxExporter.write_rich` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_سيل` | `exdata.exporter.XlsxExporter.write_cell` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_شيت` | `exdata.exporter.XlsxExporter.write_sheet` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_كولومن` | `exdata.exporter.XlsxExporter.write_column` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_جلب_فورمات` | `exdata.exporter.XlsxExporter.get_format` | دالة |
| `يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_يكسبورت` | `exdata.exporter.XlsxExporter.export` | دالة |
| `يكسداتا_يكسيبتيونس_فورمات_نوت_فاوند_خطأ` | `exdata.exceptions.FormatNotFoundError` | دالة |
| `يكسداتا_ستروكت_TYPE_تشيكينج` | `exdata.struct.TYPE_CHECKING` | ثابت |
