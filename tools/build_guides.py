#!/usr/bin/env python3
"""Builds the SEO guide pages in docs/ (English + Arabic). Run: python3 tools/build_guides.py"""
import json, os, html as H

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SITE = "https://filesweep.app"
UPDATED = "2026-12-05"

GA = r"""<script>
  window.GA_ID = "G-1YM7K8WKH2";
  window.dataLayer = window.dataLayer || [];
  function gtag(){ dataLayer.push(arguments); }
  gtag("consent", "default", { analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied",
    region: ["GB","AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","CH"] });
  gtag("consent", "default", { analytics_storage: "granted", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
  window.fsInternal = !!navigator.webdriver;
  try {
    const q = new URLSearchParams(location.search).get("internal");
    if (q === "1") localStorage.setItem("fs_internal", "1");
    if (q === "0") localStorage.removeItem("fs_internal");
    if (localStorage.getItem("fs_internal") === "1") window.fsInternal = true;
  } catch (e) {}
  if (!window.fsInternal) {
    const s = document.createElement("script");
    s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + window.GA_ID;
    document.head.appendChild(s);
    gtag("js", new Date());
    gtag("config", window.GA_ID);
  }
  document.addEventListener("click", e => {
    const a = e.target.closest("a[data-cta]");
    if (a && typeof gtag === "function" && !window.fsInternal)
      gtag("event", "guide_cta_click", { guide: document.body.dataset.guide, page_language: document.documentElement.lang });
  });
</script>"""

CSS = r"""
@font-face{font-family:"Bricolage";src:url(/fonts/bricolage.woff2) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:"Atkinson";src:url(/fonts/atkinson-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Atkinson";src:url(/fonts/atkinson-700.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"PlexAr";src:url(/fonts/plexar-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"PlexAr";src:url(/fonts/plexar-700.woff2) format("woff2");font-weight:700;font-display:swap}
body{margin:0;background:#F3F6FF;color:#161A3A;font:400 1.0625rem/1.7 "Atkinson",system-ui,sans-serif}
html[lang="ar"] body{font-family:"PlexAr",system-ui,sans-serif;line-height:1.85}
header,main,footer{width:min(780px,100% - 40px);margin:0 auto}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 0}
a{color:#4A1FE0}
.brand{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:#161A3A;font:800 1.25rem/1 "Bricolage",sans-serif}
.brand img{width:32px;height:32px;border-radius:8px}
.lang{font-weight:700;text-decoration:none}
.crumb{font-size:.9rem;color:#565C82;margin-top:18px}
.crumb a{color:#565C82}
h1{font:800 clamp(2rem,5vw,2.9rem)/1.1 "Bricolage",sans-serif;letter-spacing:-.025em;margin:16px 0 12px}
h2{font:800 1.45rem/1.3 "Bricolage",sans-serif;margin:44px 0 10px}
h3{font-size:1.1rem;margin:26px 0 6px}
html[lang="ar"] h1,html[lang="ar"] h2,html[lang="ar"] h3{font-family:"PlexAr",system-ui,sans-serif;letter-spacing:0;line-height:1.4}
.lead{font-size:1.15rem;color:#2C3160}
.muted{color:#565C82;font-size:.92rem}
.box{background:#fff;border:1px solid #D9DFF3;border-radius:16px;padding:18px 22px;margin:22px 0}
.box.warn{border-color:#FFC24A;background:#FFF9EC}
pre{background:#121548;color:#E8EBFF;padding:16px 18px;border-radius:12px;overflow-x:auto;font-size:.88rem;line-height:1.55;direction:ltr;text-align:left}
code{font-family:Consolas,"Cascadia Mono",monospace}
p code,li code{background:#E6EAFA;padding:1px 6px;border-radius:6px;font-size:.92em}
.tw{overflow-x:auto;margin:16px 0}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;font-size:.95rem;min-width:620px}
th,td{text-align:start;padding:11px 12px;border-bottom:1px solid #D9DFF3;vertical-align:top}
th{background:#121548;color:#fff}
.cta{display:block;background:linear-gradient(135deg,#4A1FE0,#1E7BFF 60%,#14B8A6);color:#fff;border-radius:20px;padding:26px 26px;margin:40px 0;text-decoration:none}
.cta strong{display:block;font:800 1.35rem/1.3 "Bricolage",sans-serif;margin-bottom:6px}
html[lang="ar"] .cta strong{font-family:"PlexAr",system-ui,sans-serif}
.cta span.btn{display:inline-block;margin-top:12px;background:#FFC24A;color:#161A3A;font-weight:700;padding:10px 18px;border-radius:999px}
.related{margin:30px 0}
.related a{display:block;margin:6px 0}
footer{border-top:1px solid #D9DFF3;margin-top:50px;padding:22px 0 40px;font-size:.9rem;color:#565C82}
footer a{color:#565C82;margin-inline-end:14px}
"""

T = {
 "en": {"dir":"ltr","home":"/","home_name":"Home","switch":"العربية","guides":"Guides","updated":"Updated 5 December 2026",
        "cta_t":"See how much space your duplicates take, free","cta_p":"FileSweep's Free Space Check scans a folder or a whole drive and shows every exact copy, with the reason it is safe to remove. No account, no card. Windows 10 and 11.",
        "cta_b":"Get FileSweep free","related":"More guides","priv":"Privacy","help":"Support","copy":"© 2026 FileSweep",
        "disclose":"Written by the FileSweep team. We make FileSweep, so we have tried to be fair about the other tools too. Checked December 2026."},
 "ar": {"dir":"rtl","home":"/?lang=ar","home_name":"الرئيسية","switch":"English","guides":"أدلة","updated":"آخر تحديث: 5 ديسمبر 2026",
        "cta_t":"اعرف كم من مساحة جهازك تأخذها الملفات المكررة، مجانًا","cta_p":"فحص المساحة المجاني في FileSweep يفحص مجلدًا أو قرصًا كاملًا ويعرض كل نسخة مطابقة مع سبب أمان حذفها. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
        "cta_b":"حمّل FileSweep مجانًا","related":"أدلة أخرى","priv":"الخصوصية","help":"الدعم","copy":"© 2026 FileSweep",
        "disclose":"كتبه فريق FileSweep. نحن من صنع FileSweep، لذلك حرصنا على الإنصاف عند الحديث عن الأدوات الأخرى. تمت المراجعة في ديسمبر 2026."},
}

PAGES = []

# ---------------------------------------------------------------- Page 1: how-to
PAGES.append({"slug":"find-duplicate-files-windows-11", "kind":"howto",
"en": {"title":"How to Find and Delete Duplicate Files in Windows 11 (3 Free Ways)",
 "desc":"Windows 11 has no built-in duplicate finder. Here are three free ways to find duplicate files: File Explorer, a PowerShell command, and a free scan with a tool, with the risks of each.",
 "h1":"How to find and delete duplicate files in Windows 11",
 "body":r"""
<p class="lead">Windows 11 does not have a built-in duplicate file finder. Storage Sense and Disk Cleanup clear temporary files and the Recycle Bin, but they do not look for copies of your photos, videos or documents. Here are three free ways to find them yourself, from simplest to most thorough.</p>

<div class="box"><strong>Before you delete anything:</strong> only remove copies inside your own folders (Pictures, Videos, Documents, Downloads, Desktop). Never delete files in <code>C:\Windows</code>, <code>C:\Program Files</code> or <code>AppData</code>, even if they look the same. Programs often need their own copy.</div>

<h2>Way 1: File Explorer (free, no install)</h2>
<p>Good for a quick look in one folder. It finds files that Windows or you named as copies, but it cannot tell if two files with different names are the same.</p>
<ol>
<li>Open File Explorer and go to the folder you want to check, for example <strong>Pictures</strong>.</li>
<li>In the search box at the top right, type <code>- Copy</code> and press Enter. Then try <code>(1)</code> and <code>(2)</code>. These are the names Windows and browsers give to copies.</li>
<li>Switch to <strong>Details</strong> view (View, then Details) and click the <strong>Size</strong> column. Files with the same size and a similar name are often copies.</li>
<li>Open both files to check they are really the same before you delete one. Deleted files go to the Recycle Bin, so you can restore them.</li>
</ol>
<p class="muted">Limits: misses copies with different names (for example the same photo saved as IMG_2041.jpg and Wedding.jpg) and is slow for big folders.</p>

<h2>Way 2: A PowerShell command (free, exact, technical)</h2>
<p>This compares what is <em>inside</em> each file using a fingerprint (a hash), so it finds true copies even when the names are different. It only lists files. It does not delete anything.</p>
<ol>
<li>Click Start, type <strong>PowerShell</strong> and open <strong>Windows PowerShell</strong>.</li>
<li>Paste this command and press Enter. Change <code>Pictures</code> to the folder you want to check.</li>
</ol>
<pre><code>Get-ChildItem "$env:USERPROFILE\Pictures" -Recurse -File |
  Get-FileHash -Algorithm SHA256 |
  Group-Object Hash | Where-Object Count -gt 1 |
  ForEach-Object { $_.Group.Path; "" }</code></pre>
<p>Each group of lines is a set of identical files. Keep one in each group and delete the others by hand in File Explorer.</p>
<p class="muted">Limits: it reads every byte of every file, so a large folder can take a long time. It shows no sizes, does not say which file is the original, and deleting is all manual.</p>

<h2>Way 3: FileSweep's free scan (easiest)</h2>
<p>FileSweep does the same content check as the PowerShell command, but shows the results in a list, sorted by how much space each copy wastes, and lets you remove copies in one step. You can scan one folder or an entire drive.</p>
<p>There are good free options, such as <strong>dupeGuru</strong> and <strong>Czkawka</strong>, which are open source and have many settings. We compare them honestly in <a href="/best-duplicate-file-finder-windows/">our duplicate finder comparison</a>.</p>
<p><strong>FileSweep</strong> (our app) is made for people who want it simple and safe:</p>
<ul>
<li>The <strong>Free Space Check</strong> scans any folder or drive and shows how much space copies take, for free.</li>
<li>For every copy it explains in plain words why it is a copy and which file is the original.</li>
<li>Windows and program folders are kept out of reach, and copies go to the Recycle Bin, never deleted for good.</li>
<li>The free version removes 10 files so you can try it. Unlimited cleaning is a one-time $14.99.</li>
</ul>

<h2>Which way should you use?</h2>
<div class="tw"><table>
<tr><th></th><th>File Explorer</th><th>PowerShell</th><th>FileSweep</th></tr>
<tr><td>Cost</td><td>Free</td><td>Free</td><td>Free Space Check is free; unlimited cleaning $14.99 once</td></tr>
<tr><td>Finds copies with different names</td><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Shows wasted space</td><td>By hand</td><td>No</td><td>Yes, for every copy</td></tr>
<tr><td>Says which file is the original</td><td>No</td><td>No</td><td>Yes, in plain words</td></tr>
<tr><td>Keeps Windows and program folders safe</td><td>No</td><td>No</td><td>Yes, always</td></tr>
<tr><td>Removing copies</td><td>One by one, by hand</td><td>One by one, by hand</td><td>In one step, to the Recycle Bin</td></tr>
<tr><td>Easy for non-technical users</td><td>Yes</td><td>No</td><td>Yes</td></tr>
<tr><td>Best for</td><td>One small folder</td><td>Technical users</td><td>Whole folders or an entire drive</td></tr>
</table></div>

<h2>Where duplicates usually hide</h2>
<ul>
<li><strong>Downloads</strong>: the same file downloaded twice becomes <code>file (1).pdf</code>.</li>
<li><strong>Phone backups</strong>: importing photos from a phone more than once.</li>
<li><strong>WhatsApp and Telegram Desktop</strong>: the same video saved from several chats.</li>
<li><strong>Old PC copies</strong>: a folder copied from an old laptop "just in case".</li>
<li><strong>Cloud sync folders</strong>: OneDrive or Google Drive folders next to a manual copy of the same files.</li>
</ul>

<h2>Common questions</h2>
<h3>Does Windows 11 have a duplicate file finder?</h3>
<p>No. Windows 11 has Storage Sense and Disk Cleanup, but neither looks for duplicate personal files. You need File Explorer search, PowerShell or a separate app.</p>
<h3>Is it safe to delete duplicate files?</h3>
<p>It is safe to delete true copies of your own files (photos, videos, documents) as long as you keep one. Do not delete duplicates inside Windows or program folders. Deleting to the Recycle Bin first lets you undo a mistake.</p>
<h3>Will deleting duplicates make my PC faster?</h3>
<p>Usually not by itself. It frees disk space. A nearly full drive can cause problems with updates and new files, so the space helps, but duplicates are not a speed problem in themselves.</p>
""",
 "faq":[("Does Windows 11 have a duplicate file finder?","No. Windows 11 has Storage Sense and Disk Cleanup, but neither looks for duplicate personal files. You need File Explorer search, PowerShell or a separate app."),
        ("Is it safe to delete duplicate files?","It is safe to delete true copies of your own files (photos, videos, documents) as long as you keep one. Do not delete duplicates inside Windows or program folders. Deleting to the Recycle Bin first lets you undo a mistake."),
        ("Will deleting duplicates make my PC faster?","Usually not by itself. It frees disk space. A nearly full drive can cause problems with updates and new files, so the space helps, but duplicates are not a speed problem in themselves.")]},
"ar": {"title":"طريقة البحث عن الملفات المكررة وحذفها في ويندوز 11 (3 طرق مجانية)",
 "desc":"ويندوز 11 لا يحتوي على أداة للبحث عن الملفات المكررة. إليك 3 طرق مجانية: مستكشف الملفات، وأمر PowerShell، وفحص مجاني بتطبيق، مع مخاطر كل طريقة.",
 "h1":"طريقة البحث عن الملفات المكررة وحذفها في ويندوز 11",
 "body":r"""
<p class="lead">ويندوز 11 لا يحتوي على أداة مدمجة للبحث عن الملفات المكررة. أداتا «استشعار التخزين» و«تنظيف القرص» تحذفان الملفات المؤقتة وتفرغان سلة المحذوفات، لكنهما لا تبحثان عن نسخ صورك أو فيديوهاتك أو مستنداتك. إليك ثلاث طرق مجانية تجدها بها بنفسك، من الأبسط إلى الأدق.</p>

<div class="box"><strong>قبل أن تحذف أي شيء:</strong> احذف النسخ داخل مجلداتك الشخصية فقط (الصور، الفيديو، المستندات، التنزيلات، سطح المكتب). لا تحذف أبدًا ملفات داخل <code>C:\Windows</code> أو <code>C:\Program Files</code> أو <code>AppData</code> حتى لو بدت متطابقة، فالبرامج تحتاج نسختها الخاصة.</div>

<h2>الطريقة 1: مستكشف الملفات (مجاني وبدون تثبيت)</h2>
<p>مناسبة لنظرة سريعة على مجلد واحد. تجد الملفات التي سمّاها ويندوز أو سمّيتها أنت كنسخ، لكنها لا تعرف إن كان ملفان باسمين مختلفين متطابقين.</p>
<ol>
<li>افتح مستكشف الملفات واذهب إلى المجلد الذي تريد فحصه، مثل <strong>الصور</strong>.</li>
<li>في مربع البحث أعلى اليمين اكتب <code>- Copy</code> أو <code>نسخة</code> واضغط Enter، ثم جرّب <code>(1)</code> و<code>(2)</code>. هذه الأسماء التي يعطيها ويندوز والمتصفحات للنسخ.</li>
<li>اختر عرض <strong>التفاصيل</strong> واضغط على عمود <strong>الحجم</strong>. الملفات التي لها نفس الحجم واسم متشابه غالبًا ما تكون نسخًا.</li>
<li>افتح الملفين وتأكد أنهما متطابقان فعلًا قبل حذف أحدهما. الملفات المحذوفة تذهب إلى سلة المحذوفات، فيمكنك استرجاعها.</li>
</ol>
<p class="muted">حدودها: لا تجد النسخ ذات الأسماء المختلفة (مثل نفس الصورة باسم IMG_2041.jpg وباسم Wedding.jpg)، وبطيئة مع المجلدات الكبيرة.</p>

<h2>الطريقة 2: أمر PowerShell (مجاني ودقيق لكنه تقني)</h2>
<p>هذا الأمر يقارن <em>محتوى</em> كل ملف باستخدام بصمة رقمية (Hash)، فيجد النسخ الحقيقية حتى لو اختلفت الأسماء. هو يعرض الملفات فقط ولا يحذف شيئًا.</p>
<ol>
<li>اضغط «ابدأ» واكتب <strong>PowerShell</strong> وافتح <strong>Windows PowerShell</strong>.</li>
<li>الصق هذا الأمر واضغط Enter. غيّر <code>Pictures</code> إلى اسم المجلد الذي تريد فحصه.</li>
</ol>
<pre><code>Get-ChildItem "$env:USERPROFILE\Pictures" -Recurse -File |
  Get-FileHash -Algorithm SHA256 |
  Group-Object Hash | Where-Object Count -gt 1 |
  ForEach-Object { $_.Group.Path; "" }</code></pre>
<p>كل مجموعة أسطر هي ملفات متطابقة. احتفظ بواحد من كل مجموعة واحذف الباقي يدويًا من مستكشف الملفات.</p>
<p class="muted">حدودها: يقرأ كل ملف بالكامل، فقد يأخذ وقتًا طويلًا مع المجلدات الكبيرة. لا يعرض الأحجام ولا يحدد الملف الأصلي، والحذف كله يدوي.</p>

<h2>الطريقة 3: فحص FileSweep المجاني (الأسهل)</h2>
<p>FileSweep يقوم بنفس فحص المحتوى الذي يقوم به أمر PowerShell، لكنه يعرض النتائج في قائمة مرتبة حسب المساحة المهدرة، ويحذف النسخ بخطوة واحدة. يمكنك فحص مجلد واحد أو قرص كامل.</p>
<p>توجد خيارات مجانية جيدة مثل <strong>dupeGuru</strong> و<strong>Czkawka</strong>، وهي مفتوحة المصدر وفيها إعدادات كثيرة. قارنّاها بإنصاف في <a href="/ar/best-duplicate-file-finder-windows/">مقارنة برامج البحث عن الملفات المكررة</a>.</p>
<p><strong>FileSweep</strong> (تطبيقنا) مصمم لمن يريد البساطة والأمان:</p>
<ul>
<li><strong>فحص المساحة المجاني</strong> يفحص أي مجلد أو قرص ويعرض كم تأخذ النسخ من المساحة، مجانًا.</li>
<li>لكل نسخة يشرح بكلمات بسيطة لماذا هي نسخة وأي ملف هو الأصلي.</li>
<li>مجلدات ويندوز والبرامج بعيدة عن متناوله، والنسخ تذهب إلى سلة المحذوفات ولا تُحذف نهائيًا.</li>
<li>النسخة المجانية تحذف 10 ملفات لتجربه. التنظيف غير المحدود بدفعة واحدة 14.99 دولار.</li>
</ul>

<h2>أي طريقة تناسبك؟</h2>
<div class="tw"><table>
<tr><th></th><th>مستكشف الملفات</th><th>PowerShell</th><th>FileSweep</th></tr>
<tr><td>التكلفة</td><td>مجاني</td><td>مجاني</td><td>فحص المساحة مجاني؛ التنظيف غير المحدود 14.99 دولار مرة واحدة</td></tr>
<tr><td>يجد النسخ ذات الأسماء المختلفة</td><td>لا</td><td>نعم</td><td>نعم</td></tr>
<tr><td>يعرض المساحة المهدرة</td><td>يدويًا</td><td>لا</td><td>نعم، لكل نسخة</td></tr>
<tr><td>يحدد الملف الأصلي</td><td>لا</td><td>لا</td><td>نعم، بكلمات بسيطة</td></tr>
<tr><td>يحمي مجلدات ويندوز والبرامج</td><td>لا</td><td>لا</td><td>نعم، دائمًا</td></tr>
<tr><td>حذف النسخ</td><td>واحدًا واحدًا يدويًا</td><td>واحدًا واحدًا يدويًا</td><td>بخطوة واحدة إلى سلة المحذوفات</td></tr>
<tr><td>سهل لغير التقنيين</td><td>نعم</td><td>لا</td><td>نعم</td></tr>
<tr><td>الأنسب لـ</td><td>مجلد صغير واحد</td><td>المستخدم التقني</td><td>مجلدات كاملة أو قرص كامل</td></tr>
</table></div>

<h2>أين تختبئ الملفات المكررة عادة؟</h2>
<ul>
<li><strong>التنزيلات</strong>: الملف الذي حمّلته مرتين يصبح <code>file (1).pdf</code>.</li>
<li><strong>نسخ صور الجوال</strong>: نقل الصور من الجوال إلى الكمبيوتر أكثر من مرة.</li>
<li><strong>واتساب وتيليجرام على الكمبيوتر</strong>: نفس الفيديو محفوظ من عدة محادثات.</li>
<li><strong>نسخ الجهاز القديم</strong>: مجلد نُقل من اللابتوب القديم «احتياطًا».</li>
<li><strong>مجلدات المزامنة</strong>: مجلد OneDrive أو Google Drive بجانب نسخة يدوية من نفس الملفات.</li>
</ul>

<h2>أسئلة شائعة</h2>
<h3>هل في ويندوز 11 أداة للبحث عن الملفات المكررة؟</h3>
<p>لا. في ويندوز 11 «استشعار التخزين» و«تنظيف القرص»، لكن لا أحد منهما يبحث عن الملفات الشخصية المكررة. تحتاج إلى بحث مستكشف الملفات أو PowerShell أو تطبيق منفصل.</p>
<h3>هل حذف الملفات المكررة آمن؟</h3>
<p>حذف النسخ الحقيقية من ملفاتك الشخصية (صور، فيديو، مستندات) آمن ما دمت تحتفظ بنسخة واحدة. لا تحذف المكررات داخل مجلدات ويندوز أو البرامج. الحذف إلى سلة المحذوفات أولًا يسمح لك بالتراجع عن الخطأ.</p>
<h3>هل حذف المكررات يسرّع الكمبيوتر؟</h3>
<p>غالبًا لا بحد ذاته. هو يوفّر مساحة على القرص. القرص الممتلئ تقريبًا قد يسبب مشاكل في التحديثات وحفظ الملفات الجديدة، فالمساحة مفيدة، لكن المكررات ليست سببًا للبطء بحد ذاتها.</p>
""",
 "faq":[("هل في ويندوز 11 أداة للبحث عن الملفات المكررة؟","لا. في ويندوز 11 «استشعار التخزين» و«تنظيف القرص»، لكن لا أحد منهما يبحث عن الملفات الشخصية المكررة. تحتاج إلى بحث مستكشف الملفات أو PowerShell أو تطبيق منفصل."),
        ("هل حذف الملفات المكررة آمن؟","حذف النسخ الحقيقية من ملفاتك الشخصية آمن ما دمت تحتفظ بنسخة واحدة. لا تحذف المكررات داخل مجلدات ويندوز أو البرامج. الحذف إلى سلة المحذوفات أولًا يسمح لك بالتراجع."),
        ("هل حذف المكررات يسرّع الكمبيوتر؟","غالبًا لا بحد ذاته. هو يوفّر مساحة على القرص، والقرص الممتلئ قد يسبب مشاكل في التحديثات، لكن المكررات ليست سببًا للبطء بحد ذاتها.")]},
})

# ---------------------------------------------------------------- Page 2: comparison
PAGES.append({"slug":"best-duplicate-file-finder-windows", "kind":"article",
"en": {"title":"Best Duplicate File Finders for Windows 10 and 11: An Honest Comparison",
 "desc":"An honest comparison of duplicate file finders for Windows: dupeGuru, Czkawka, AllDup and FileSweep. Price, ease of use, safety and who each one suits.",
 "h1":"Duplicate file finders for Windows: an honest comparison",
 "body":r"""
<p class="lead">There are several good duplicate finders for Windows, and some are completely free. The right one depends on how technical you are and how much you want to control. Here is a fair look at four of them, including ours.</p>

<h2>The short version</h2>
<ul>
<li><strong>Want free and lots of control?</strong> Try <strong>Czkawka</strong> or <strong>AllDup</strong>.</li>
<li><strong>Like a classic open-source tool?</strong> <strong>dupeGuru</strong> has been around for years.</li>
<li><strong>Want the simplest, safest option for a family PC?</strong> That is what <strong>FileSweep</strong> is built for. The scan is free; cleaning is a one-time $14.99.</li>
</ul>

<h2>Side by side</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>Price</td><td>Free scan + 10 removals; $14.99 once for unlimited</td><td>Free, open source</td><td>Free, open source</td><td>Free (freeware)</td></tr>
<tr><td>Systems</td><td>Windows 10, 11</td><td>Windows, Mac, Linux</td><td>Windows, Mac, Linux</td><td>Windows</td></tr>
<tr><td>Exact copies (same content)</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Similar photos / music</td><td>No, exact copies only</td><td>Yes (picture and music modes)</td><td>Yes, plus more cleanup tools</td><td>Yes</td></tr>
<tr><td>Explains why each file is a copy</td><td>Yes, in plain words</td><td>Shows groups</td><td>Shows groups</td><td>Shows groups</td></tr>
<tr><td>Protects system folders</td><td>Yes, always</td><td>You choose folders</td><td>You choose folders</td><td>You choose folders</td></tr>
<tr><td>Where removed files go</td><td>Recycle Bin only</td><td>Your choice</td><td>Your choice</td><td>Your choice</td></tr>
<tr><td>Best for</td><td>Non-technical users who want it safe</td><td>Users who like open source</td><td>Power users</td><td>Power users who want many options</td></tr>
</table></div>
<p class="muted">Based on each project's own website and listings, checked December 2026. Features change, so check the latest version before you choose. If we got something wrong, email filesweep.help@gmail.com and we will fix it.</p>

<h2>dupeGuru</h2>
<p>A long-running, free, open-source duplicate finder for Windows, Mac and Linux. It has special modes for pictures and music, and lets you tune how strict the match is. Its latest Windows version listed on download sites is 4.3.1. It is a solid choice if you are comfortable with settings and checking results yourself. See also our page on <a href="/dupeguru-alternative/">dupeGuru alternatives</a>.</p>

<h2>Czkawka</h2>
<p>A fast, free, open-source tool that is still actively updated in 2026. Besides duplicates it can find similar images and videos, empty folders, large files, broken files and more. It has many options, which is great for power users but can be a lot for someone who just wants space back.</p>

<h2>AllDup</h2>
<p>A free Windows program with a very wide set of search options: by content, name, date, similar pictures and more. Powerful, with a busy interface.</p>

<h2>FileSweep (ours)</h2>
<p>FileSweep does one thing: it finds exact copies on a Windows PC and helps you remove them safely. For every copy it shows, in plain words, why it is a copy and which file is the original. Windows, Program Files and app data are kept out of reach, and removed copies go to the Recycle Bin, so nothing is deleted for good.</p>
<p>What it does <strong>not</strong> do: it does not find similar-looking photos, and it does not run on Mac or Linux. If you need those, one of the free tools above is a better fit.</p>
<p>Price: the Free Space Check and 10 removals are free with no time limit. Unlimited cleaning is $14.99 once for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee.</p>

<h2>How to choose</h2>
<ol>
<li>If you only want to know how much space copies take, any of these will tell you for free.</li>
<li>If you want to fine-tune matching or find similar photos, pick Czkawka, AllDup or dupeGuru.</li>
<li>If you are cleaning a parent's PC or you worry about deleting the wrong thing, try FileSweep's free scan.</li>
</ol>
""",
 "faq":[]},
"ar": {"title":"أفضل برامج البحث عن الملفات المكررة لويندوز 10 و11: مقارنة منصفة",
 "desc":"مقارنة منصفة لبرامج البحث عن الملفات المكررة في ويندوز: dupeGuru وCzkawka وAllDup وFileSweep. السعر وسهولة الاستخدام والأمان ولمن يناسب كل برنامج.",
 "h1":"برامج البحث عن الملفات المكررة لويندوز: مقارنة منصفة",
 "body":r"""
<p class="lead">توجد عدة برامج جيدة للبحث عن الملفات المكررة في ويندوز، وبعضها مجاني بالكامل. البرنامج المناسب يعتمد على خبرتك التقنية ومدى التحكم الذي تريده. إليك نظرة منصفة على أربعة منها، ومعها برنامجنا.</p>

<h2>الخلاصة</h2>
<ul>
<li><strong>تريد برنامجًا مجانيًا وتحكمًا كبيرًا؟</strong> جرّب <strong>Czkawka</strong> أو <strong>AllDup</strong>.</li>
<li><strong>تحب الأدوات مفتوحة المصدر المعروفة؟</strong> <strong>dupeGuru</strong> موجود منذ سنوات.</li>
<li><strong>تريد الأبسط والأكثر أمانًا لجهاز العائلة؟</strong> لهذا صُمم <strong>FileSweep</strong>. الفحص مجاني، والتنظيف بدفعة واحدة 14.99 دولار.</li>
</ul>

<h2>مقارنة جنبًا إلى جنب</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>السعر</td><td>فحص مجاني + حذف 10 ملفات؛ 14.99 دولار مرة واحدة للتنظيف غير المحدود</td><td>مجاني ومفتوح المصدر</td><td>مجاني ومفتوح المصدر</td><td>مجاني</td></tr>
<tr><td>الأنظمة</td><td>ويندوز 10 و11</td><td>ويندوز وماك ولينكس</td><td>ويندوز وماك ولينكس</td><td>ويندوز</td></tr>
<tr><td>النسخ المطابقة (نفس المحتوى)</td><td>نعم</td><td>نعم</td><td>نعم</td><td>نعم</td></tr>
<tr><td>الصور والأغاني المتشابهة</td><td>لا، النسخ المطابقة فقط</td><td>نعم (وضع للصور والموسيقى)</td><td>نعم، مع أدوات تنظيف أخرى</td><td>نعم</td></tr>
<tr><td>يشرح لماذا الملف نسخة</td><td>نعم، بكلمات بسيطة</td><td>يعرض مجموعات</td><td>يعرض مجموعات</td><td>يعرض مجموعات</td></tr>
<tr><td>يحمي مجلدات النظام</td><td>نعم، دائمًا</td><td>أنت تختار المجلدات</td><td>أنت تختار المجلدات</td><td>أنت تختار المجلدات</td></tr>
<tr><td>أين تذهب الملفات المحذوفة</td><td>سلة المحذوفات فقط</td><td>حسب اختيارك</td><td>حسب اختيارك</td><td>حسب اختيارك</td></tr>
<tr><td>الأنسب لـ</td><td>غير التقنيين الذين يريدون الأمان</td><td>محبي المصادر المفتوحة</td><td>المستخدم المحترف</td><td>المحترف الذي يريد خيارات كثيرة</td></tr>
</table></div>
<p class="muted">بناءً على موقع كل برنامج وصفحاته في مواقع التحميل، تمت المراجعة في ديسمبر 2026. الميزات تتغير، فتأكد من آخر إصدار قبل الاختيار. إن وجدت خطأ راسلنا على filesweep.help@gmail.com وسنصححه.</p>

<h2>dupeGuru</h2>
<p>برنامج مجاني ومفتوح المصدر معروف منذ سنوات، يعمل على ويندوز وماك ولينكس. فيه أوضاع خاصة للصور والموسيقى، ويسمح بضبط دقة المطابقة. آخر إصدار لويندوز في مواقع التحميل هو 4.3.1. خيار جيد إن كنت مرتاحًا مع الإعدادات ومراجعة النتائج بنفسك. انظر أيضًا صفحة <a href="/ar/dupeguru-alternative/">بدائل dupeGuru</a>.</p>

<h2>Czkawka</h2>
<p>أداة سريعة ومجانية ومفتوحة المصدر، وما زالت تتحدث باستمرار في 2026. إلى جانب المكررات تجد الصور والفيديوهات المتشابهة والمجلدات الفارغة والملفات الكبيرة والملفات التالفة وغيرها. خياراتها كثيرة، وهذا ممتاز للمحترفين لكنه قد يكون كثيرًا على من يريد استعادة المساحة فقط.</p>

<h2>AllDup</h2>
<p>برنامج مجاني لويندوز فيه خيارات بحث واسعة جدًا: حسب المحتوى والاسم والتاريخ والصور المتشابهة وغيرها. قوي، وواجهته مزدحمة.</p>

<h2>FileSweep (برنامجنا)</h2>
<p>FileSweep يقوم بشيء واحد: يجد النسخ المطابقة على كمبيوتر ويندوز ويساعدك على حذفها بأمان. لكل نسخة يشرح بكلمات بسيطة لماذا هي نسخة وأي ملف هو الأصلي. مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله، والنسخ المحذوفة تذهب إلى سلة المحذوفات، فلا شيء يُحذف نهائيًا.</p>
<p>ما <strong>لا</strong> يفعله: لا يجد الصور المتشابهة في الشكل، ولا يعمل على ماك أو لينكس. إن كنت تحتاج ذلك، فأحد البرامج المجانية أعلاه أنسب لك.</p>
<p>السعر: فحص المساحة المجاني وحذف 10 ملفات مجانًا بدون حد زمني. التنظيف غير المحدود 14.99 دولار مرة واحدة لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا.</p>

<h2>كيف تختار؟</h2>
<ol>
<li>إن كنت تريد فقط معرفة كم تأخذ النسخ من المساحة، فأي برنامج منها يخبرك مجانًا.</li>
<li>إن كنت تريد ضبط المطابقة أو البحث عن الصور المتشابهة، فاختر Czkawka أو AllDup أو dupeGuru.</li>
<li>إن كنت تنظف جهاز والديك أو تخاف من حذف شيء مهم، فجرّب الفحص المجاني في FileSweep.</li>
</ol>
""",
 "faq":[]},
})

# ---------------------------------------------------------------- Page 3: dupeGuru alternative
PAGES.append({"slug":"dupeguru-alternative", "kind":"article",
"en": {"title":"dupeGuru Alternative for Windows: When a Simpler Tool Fits Better",
 "desc":"Looking for a dupeGuru alternative on Windows? dupeGuru is free and good. Here is when Czkawka, AllDup or FileSweep may suit you better, and when to stay with dupeGuru.",
 "h1":"Looking for a dupeGuru alternative on Windows?",
 "body":r"""
<p class="lead">dupeGuru is a well-known free, open-source duplicate finder, and for many people it works well. If it is doing the job for you, you may not need anything else. But people look for alternatives for a few common reasons. Here they are, with an honest suggestion for each.</p>

<h2>Why people look for a dupeGuru alternative</h2>
<h3>1. "The results are hard to judge"</h3>
<p>dupeGuru shows groups of matching files and leaves the decision to you. If you are not sure which file is the original, or whether a file is safe to remove, that can feel risky.</p>
<p><strong>Try:</strong> <a href="/">FileSweep</a>. For every copy it explains in plain words why it is a copy and which file is the original, and it keeps the original for you.</p>

<h3>2. "I'm scared of deleting the wrong thing"</h3>
<p>With any tool, scanning the whole C: drive can list files that programs need.</p>
<p><strong>Try:</strong> FileSweep keeps Windows, Program Files and app data out of reach and only moves copies to the Recycle Bin, so you can restore anything. Whatever tool you use, scan your personal folders (Pictures, Videos, Documents, Downloads), not system folders.</p>

<h3>3. "I want more features and a tool that's updated often"</h3>
<p>The latest dupeGuru version for Windows on download sites is 4.3.1.</p>
<p><strong>Try:</strong> <strong>Czkawka</strong>. It is free, open source, actively updated in 2026, and goes beyond duplicates: similar images and videos, empty folders, big files and more. <strong>AllDup</strong> is another free option with a very wide set of search filters.</p>

<h3>4. "I need similar photos, not just exact copies"</h3>
<p><strong>Try:</strong> Czkawka or AllDup, or stay with dupeGuru's picture mode. FileSweep finds exact copies only, so it is not the right tool for this.</p>

<h2>Quick comparison</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>Price</td><td>Free scan, $14.99 once to clean</td><td>Free</td><td>Free</td><td>Free</td></tr>
<tr><td>Plain-language reasons</td><td>Yes</td><td>No</td><td>No</td><td>No</td></tr>
<tr><td>System folders protected</td><td>Always</td><td>You choose</td><td>You choose</td><td>You choose</td></tr>
<tr><td>Removed copies go to Recycle Bin</td><td>Always</td><td>Your choice</td><td>Your choice</td><td>Your choice</td></tr>
<tr><td>Similar photos</td><td>No, exact copies only</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Best for</td><td>Non-technical users</td><td>Open-source fans</td><td>Power users</td><td>Power users</td></tr>
</table></div>
<p class="muted">Checked December 2026. See the full <a href="/best-duplicate-file-finder-windows/">comparison of duplicate finders for Windows</a>.</p>

<h2>Our honest advice</h2>
<p>If you are technical and happy with dupeGuru, keep it. If you want more power for free, try Czkawka. If you are cleaning a family PC and want something that explains itself and cannot touch system files, try FileSweep's Free Space Check. It costs nothing to see the results.</p>
""",
 "faq":[]},
"ar": {"title":"بديل dupeGuru لويندوز: متى تناسبك أداة أبسط؟",
 "desc":"تبحث عن بديل لبرنامج dupeGuru على ويندوز؟ dupeGuru مجاني وجيد. إليك متى يناسبك Czkawka أو AllDup أو FileSweep أكثر، ومتى تبقى على dupeGuru.",
 "h1":"تبحث عن بديل لبرنامج dupeGuru على ويندوز؟",
 "body":r"""
<p class="lead">dupeGuru برنامج معروف ومجاني ومفتوح المصدر للبحث عن الملفات المكررة، ويعمل جيدًا لكثير من الناس. إن كان يؤدي المهمة لك فقد لا تحتاج غيره. لكن الناس يبحثون عن بدائل لأسباب متكررة، وإليك كل سبب مع اقتراح منصف.</p>

<h2>لماذا يبحث الناس عن بديل لـ dupeGuru؟</h2>
<h3>1. «النتائج صعبة الفهم»</h3>
<p>dupeGuru يعرض مجموعات من الملفات المتطابقة ويترك القرار لك. إن لم تكن متأكدًا أي ملف هو الأصلي، أو هل حذف الملف آمن، فقد تشعر بالقلق.</p>
<p><strong>جرّب:</strong> <a href="/?lang=ar">FileSweep</a>. لكل نسخة يشرح بكلمات بسيطة لماذا هي نسخة وأي ملف هو الأصلي، ويحتفظ لك بالأصل.</p>

<h3>2. «أخاف أن أحذف شيئًا مهمًا»</h3>
<p>مع أي برنامج، فحص قرص C: كاملًا قد يُظهر ملفات تحتاجها البرامج.</p>
<p><strong>جرّب:</strong> FileSweep يُبقي مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله، وينقل النسخ إلى سلة المحذوفات فقط، فيمكنك استرجاع أي شيء. وأيًا كان البرنامج، افحص مجلداتك الشخصية (الصور، الفيديو، المستندات، التنزيلات) وليس مجلدات النظام.</p>

<h3>3. «أريد ميزات أكثر وأداة تتحدث باستمرار»</h3>
<p>آخر إصدار من dupeGuru لويندوز في مواقع التحميل هو 4.3.1.</p>
<p><strong>جرّب:</strong> <strong>Czkawka</strong>. مجاني ومفتوح المصدر ويتحدث باستمرار في 2026، ويتجاوز المكررات إلى الصور والفيديوهات المتشابهة والمجلدات الفارغة والملفات الكبيرة وغيرها. و<strong>AllDup</strong> خيار مجاني آخر بفلاتر بحث كثيرة جدًا.</p>

<h3>4. «أحتاج الصور المتشابهة وليس النسخ المطابقة فقط»</h3>
<p><strong>جرّب:</strong> Czkawka أو AllDup، أو ابقَ على وضع الصور في dupeGuru. FileSweep يجد النسخ المطابقة فقط، فهو ليس الأداة المناسبة لهذا.</p>

<h2>مقارنة سريعة</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>السعر</td><td>فحص مجاني، 14.99 دولار مرة واحدة للتنظيف</td><td>مجاني</td><td>مجاني</td><td>مجاني</td></tr>
<tr><td>شرح بكلمات بسيطة</td><td>نعم</td><td>لا</td><td>لا</td><td>لا</td></tr>
<tr><td>حماية مجلدات النظام</td><td>دائمًا</td><td>أنت تختار</td><td>أنت تختار</td><td>أنت تختار</td></tr>
<tr><td>النسخ المحذوفة تذهب لسلة المحذوفات</td><td>دائمًا</td><td>حسب اختيارك</td><td>حسب اختيارك</td><td>حسب اختيارك</td></tr>
<tr><td>الصور المتشابهة</td><td>لا، النسخ المطابقة فقط</td><td>نعم</td><td>نعم</td><td>نعم</td></tr>
<tr><td>الأنسب لـ</td><td>غير التقنيين</td><td>محبي المصادر المفتوحة</td><td>المحترفين</td><td>المحترفين</td></tr>
</table></div>
<p class="muted">تمت المراجعة في ديسمبر 2026. انظر <a href="/ar/best-duplicate-file-finder-windows/">المقارنة الكاملة لبرامج البحث عن المكررات</a>.</p>

<h2>نصيحتنا بصراحة</h2>
<p>إن كنت تقنيًا وراضيًا عن dupeGuru فابقَ عليه. إن أردت قوة أكبر مجانًا فجرّب Czkawka. وإن كنت تنظف جهاز العائلة وتريد برنامجًا يشرح ما يفعل ولا يمكنه لمس ملفات النظام، فجرّب فحص المساحة المجاني في FileSweep. رؤية النتائج لا تكلفك شيئًا.</p>
""",
 "faq":[]},
})


def url(lang, slug):
    return f"{SITE}/{'ar/' if lang=='ar' else ''}{slug}/"

def render(page, lang):
    t, d, slug = T[lang], page[lang], page["slug"]
    other = "en" if lang == "ar" else "ar"
    me, them = url(lang, slug), url(other, slug)
    ld = [{"@context":"https://schema.org","@type":"Article","headline":d["h1"],"description":d["desc"],
           "inLanguage":lang,"datePublished":UPDATED,"dateModified":UPDATED,"mainEntityOfPage":me,
           "image":f"{SITE}/img/app.jpg","author":{"@type":"Organization","name":"FileSweep","url":SITE+"/"},
           "publisher":{"@type":"Organization","name":"FileSweep","logo":{"@type":"ImageObject","url":f"{SITE}/img/logo.png"}}},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"FileSweep","item":SITE+t["home"]},
            {"@type":"ListItem","position":2,"name":d["h1"],"item":me}]}]
    if d["faq"]:
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d["faq"]]})
    rel = "".join(f'<a href="/{"ar/" if lang=="ar" else ""}{p["slug"]}/">{H.escape(p[lang]["h1"])}</a>'
                  for p in PAGES if p is not page)
    ldjs = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(d['title'])}</title>
<meta name="description" content="{H.escape(d['desc'])}">
<link rel="canonical" href="{me}">
<link rel="alternate" hreflang="{lang}" href="{me}">
<link rel="alternate" hreflang="{other}" href="{them}">
<link rel="alternate" hreflang="x-default" href="{url('en', slug)}">
<meta property="og:title" content="{H.escape(d['title'])}">
<meta property="og:description" content="{H.escape(d['desc'])}">
<meta property="og:image" content="{SITE}/img/app.jpg">
<meta property="og:url" content="{me}">
<meta property="og:type" content="article">
<meta property="og:locale" content="{'ar_SA' if lang=='ar' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.png">
<link rel="preload" href="/fonts/{'plexar-400' if lang=='ar' else 'atkinson-400'}.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
{ldjs}
{GA}
</head>
<body data-guide="{slug}">
<header>
<a class="brand" href="{t['home']}"><img src="/img/logo-128.png" alt="" width="32" height="32">FileSweep</a>
<a class="lang" href="{them.replace(SITE,'')}" hreflang="{other}" lang="{other}">{t['switch']}</a>
</header>
<main>
<nav class="crumb" aria-label="Breadcrumb"><a href="{t['home']}">FileSweep</a> › {t['guides']}</nav>
<article>
<h1>{d['h1']}</h1>
<p class="muted">{t['updated']}</p>
{d['body']}
<a class="cta" href="{t['home']}" data-cta="1"><strong>{t['cta_t']}</strong>{t['cta_p']}<br><span class="btn">{t['cta_b']}</span></a>
<p class="muted">{t['disclose']}</p>
</article>
<section class="related"><h2>{t['related']}</h2>{rel}</section>
</main>
<footer><a href="{t['home']}">FileSweep</a><a href="/privacy.html">{t['priv']}</a><a href="mailto:filesweep.help@gmail.com">{t['help']}</a><br>{t['copy']}</footer>
</body>
</html>
"""

for p in PAGES:
    for lang in ("en", "ar"):
        d = os.path.join(ROOT, "ar" if lang == "ar" else "", p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(render(p, lang))
        print("wrote", os.path.relpath(os.path.join(d, "index.html"), ROOT))
