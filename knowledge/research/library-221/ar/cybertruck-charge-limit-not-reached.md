# لم تصل Cybertruck إلى حد الشحن. هل انقطع الشحن أم لم يبدأ أصلاً؟

[RNG Research](https://rng-t.com/ar/research/cybertruck-charge-limit-not-reached/?utm_source=github&utm_medium=referral&utm_campaign=research221)

هل أظهرت الشاشة قدرة شحن واردة من المحطة؟ إذا ظهرت قدرة الشحن وزاد المدى المكتسب خلال الجلسة ثم توقف الشحن، فقد بدأ بالفعل. ثبات النسبة المئوية وحده لا يحسم الأمر.

لماذا يضيء المنفذ بالأزرق؟

وفق الدليل الأمريكي، يعني الأزرق الثابت أن الكابل موصول من دون شحن. راجع الجدول الزمني. يشير الأزرق الوامض إلى تبادل البيانات قبل بدء نقل الطاقة. مع Powershare قد يعني الأخضر الوامض أن السيارة تزوّد جهة أخرى بالطاقة. تحقق من اتجاه التدفق على الشاشة.

كيف تفرّق بين التنبيهين؟

عند ظهور CP_a053 تتعرف السيارة على الموصل لكن المحطة لا تتواصل معها، فلا يبدأ الشحن. أما CP_a046 فيعني أن الشحن توقف بسبب انقطاع الاتصال بمعدات الشحن. يشير الأحمر إلى توقف الشحن بسبب خلل، ولا يحدد اللون وحده القطعة المعطلة.

راجع سجل Supercharger أو اسأل المشغّل عن وقت البدء والانتهاء والطاقة المنقولة إن توفرت البيانات. احتفظ بنص التنبيه وحد الشحن ورقم المحطة. وقت توصيل الكابل وحده لا يثبت بدء الشحن. لا تستخدم معدات تالفة.

غياب الإيصال لا يعني أن الشحن لم يبدأ. إذا سجّلت المحطة طاقة منقولة أكبر من صفر كيلوواط ساعة لهذه الجلسة فقد انتقلت طاقة بالفعل. إذا لم تتوفر بيانات المحطة فدوّن الوقت والتنبيه الظاهر على الشاشة.

مراجع تسلا الأمريكية

Tesla · Charging Instructions · Charge Port Light

Tesla · Troubleshooting Alerts · CP_a053 / CP_a046

Tesla · Supercharging · Charging History

---

- <https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-06CC33AC-2D99-4E39-8E8A-B4248FA1FD9C.html>
- <https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-9A3F0F72-71F4-433D-B68B-0A472A9359DF.html>
- <https://www.tesla.com/support/charging/supercharging>

## اقرأ أيضًا

- [لماذا أصبح تسارع تسلا أبطأ والشحن يستغرق وقتًا أطول؟](tesla-reduced-acceleration-slow-charging.md)
- [في شاشة ⁦Off-Road Vitals⁩ في سايبرتراك ظهرت درجة الحرارة بالأصفر أو الأحمر. كيف أعرف إن كانت للمحرك أم للبطارية؟](cybertruck-off-road-vitals-temperature.md)
- [أعادت شاشة Cybertruck تشغيل نفسها بعد التحديث. كيف أراجع توقيت المشكلة؟](cybertruck-display-restart-after-update.md)
