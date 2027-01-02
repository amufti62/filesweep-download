#!/usr/bin/env python3
"""Builds the SEO guide pages in docs/. Run: python3 tools/build_guides.py

English only since 2026-12-28: the Arabic texts stay in this file, but /ar/ pages are written as
redirects to the matching English page. Set PUBLISH_AR = True to build them again (tools/arabic/README.md).
New pages need no "ar" entry."""
import datetime, json, os, html as H

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SITE = "https://filesweep.app"
PUBLISH_AR = False
UPDATED = "2026-12-06"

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
th a{color:#fff}
.cta{display:block;background:linear-gradient(135deg,#4A1FE0,#1E7BFF 60%,#14B8A6);color:#fff;border-radius:20px;padding:26px 26px;margin:40px 0;text-decoration:none}
.cta strong{display:block;font:800 1.35rem/1.3 "Bricolage",sans-serif;margin-bottom:6px}
html[lang="ar"] .cta strong{font-family:"PlexAr",system-ui,sans-serif}
.btn{display:inline-block;background:#FFC24A;color:#161A3A;font-weight:700;padding:10px 18px;border-radius:999px;text-decoration:none}
.cta .btn{margin-top:12px}
figure{margin:22px 0}
figure img{display:block;width:100%;height:auto;border:1px solid #D9DFF3;border-radius:12px}
figure.narrow img{max-width:520px}
figcaption{color:#565C82;font-size:.92rem;margin-top:8px}
table.slim{min-width:0}
.related{margin:30px 0}
.related a{display:block;margin:6px 0}
footer{border-top:1px solid #D9DFF3;margin-top:50px;padding:22px 0 40px;font-size:.9rem;color:#565C82}
footer a{color:#565C82;margin-inline-end:14px}
"""

CSS_EN = "\n".join(l for l in CSS.split("\n") if "PlexAr" not in l and 'lang="ar"' not in l and not l.startswith(".lang"))

T = {
 "en": {"dir":"ltr","home":"/","home_name":"Home","switch":"العربية","guides":"Guides","updated":"Updated ",
        "cta_t":"See how much space your duplicates take, free","cta_p":"FileSweep's Free Space Check scans a folder or an entire drive and shows every exact copy, with the reason it's safe to remove. No sign-up, no credit card. Windows 10 and 11.",
        "cta_b":"Get FileSweep free","related":"More guides","priv":"Privacy","help":"Support","copy":"© 2026 FileSweep",
        "disclose":"Written by the FileSweep team. Facts about other tools come from their own websites. Checked December 2026."},
 "ar": {"dir":"rtl","home":"/?lang=ar","home_name":"الرئيسية","switch":"English","guides":"أدلة","updated":"آخر تحديث: 6 ديسمبر 2026",
        "cta_t":"اعرف كم من مساحة جهازك تأخذها الملفات المكررة، مجانًا","cta_p":"فحص المساحة المجاني في FileSweep يفحص مجلدًا أو قرصًا كاملًا ويعرض كل نسخة مطابقة مع سبب أمان حذفها. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
        "cta_b":"حمّل FileSweep مجانًا","related":"أدلة أخرى","priv":"الخصوصية","help":"الدعم","copy":"© 2026 FileSweep",
        "disclose":"كتبه فريق FileSweep. المعلومات عن البرامج الأخرى من مواقعها الرسمية. تمت المراجعة في ديسمبر 2026."},
}

PAGES = []

# ---------------------------------------------------------------- Page 1: how-to
PAGES.append({"slug":"find-duplicate-files-windows-11", "kind":"howto",
"en": {"title":"How to Find and Delete Duplicate Files in Windows 11 (3 Free Ways)",
 "desc":"Windows 11 has no built-in duplicate finder. Here are three free ways to find duplicate files: File Explorer, a PowerShell command, and a free scan with a tool, with the risks of each.",
 "h1":"How to find and delete duplicate files in Windows 11", "mod":"2026-12-24",
 "body":r"""
<p class="lead">Windows 11 doesn't have a built-in duplicate file finder. Storage Sense and Disk Cleanup clear temporary files and the Recycle Bin, but they don't look for copies of your photos, videos or documents. Here are three free ways to find them yourself, from simplest to most thorough.</p>

<div class="box"><strong>Before you delete anything:</strong> only remove copies inside your own folders (Pictures, Videos, Documents, Downloads, Desktop). Never delete files in <code>C:\Windows</code>, <code>C:\Program Files</code> or <code>AppData</code>, even if they look the same. Programs often need their own copy.</div>

<h2>Way 1: File Explorer (free, no install)</h2>
<p>Good for a quick look in one folder. It finds files that Windows or you named as copies, but it can't tell if two files with different names are the same.</p>
<ol>
<li>Open File Explorer and go to the folder you want to check, for example <strong>Pictures</strong>.</li>
<li>In the search box at the top right, type <code>- Copy</code> and press Enter. Then try <code>(1)</code> and <code>(2)</code>. These are the names Windows and browsers give to copies.</li>
<li>Switch to <strong>Details</strong> view (View, then Details) and click the <strong>Size</strong> column. Files with the same size and a similar name are often copies.</li>
<li>Open both files to check they are really the same before you delete one. Deleted files go to the Recycle Bin, so you can restore them.</li>
</ol>
<p class="muted">Limits: misses copies with different names (for example the same photo saved as IMG_2041.jpg and Wedding.jpg) and is slow for big folders.</p>

<h2>Way 2: A PowerShell command (free, exact, technical)</h2>
<p>This compares what is <em>inside</em> each file using a fingerprint (a hash), so it finds true copies even when the names are different. It only lists files. It doesn't delete anything.</p>
<ol>
<li>Click Start, type <strong>PowerShell</strong> and open <strong>Windows PowerShell</strong>.</li>
<li>Paste this command and press Enter. Change <code>Pictures</code> to the folder you want to check.</li>
</ol>
<pre><code>Get-ChildItem "$env:USERPROFILE\Pictures" -Recurse -File |
  Get-FileHash -Algorithm SHA256 |
  Group-Object Hash | Where-Object Count -gt 1 |
  ForEach-Object { $_.Group.Path; "" }</code></pre>
<p>Each group of lines is a set of identical files. Keep one in each group and delete the others by hand in File Explorer.</p>
<p class="muted">Limits: it reads every byte of every file, so a large folder can take a long time. It shows no sizes, doesn't say which file is the original, and deleting is all manual.</p>

<h2>Way 3: FileSweep's free scan (easiest)</h2>
<p>FileSweep does the same content check as the PowerShell command, but shows the results in a list, sorted by how much space each copy wastes, and lets you remove copies in one step. You can scan one folder or an entire drive.</p>
<p>General duplicate finders show long lists of matching files and leave every decision to you. <a href="/best-duplicate-file-finder-windows/">See how they compare</a>.</p>
<p><strong>FileSweep</strong> (our app) is made for people who want it simple and safe:</p>
<ul>
<li>The <strong>Free Space Check</strong> scans any folder or your entire drive and shows how much space copies take, for free.</li>
<li>For every copy it explains in plain English why it's a copy and which file is the original.</li>
<li>Windows and program folders are off limits, and copies go to the Recycle Bin, never permanently deleted.</li>
<li>The free version removes 10 files so you can try it. Unlimited cleaning is a one-time $14.99.</li>
</ul>

<h2>Which way should you use?</h2>
<div class="tw"><table>
<tr><th></th><th>File Explorer</th><th>PowerShell</th><th>FileSweep</th></tr>
<tr><td>Cost</td><td>Free</td><td>Free</td><td>Free Space Check is free; unlimited cleaning is a one-time $14.99</td></tr>
<tr><td>Finds copies with different names</td><td>No</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Shows wasted space</td><td>By hand</td><td>No</td><td>Yes, for every copy</td></tr>
<tr><td>Says which file is the original</td><td>No</td><td>No</td><td>Yes, in plain English</td></tr>
<tr><td>Keeps Windows and program folders safe</td><td>No</td><td>No</td><td>Yes, always</td></tr>
<tr><td>Removing copies</td><td>One by one, by hand</td><td>One by one, by hand</td><td>In one step, to the Recycle Bin</td></tr>
<tr><td>Easy for non-technical users</td><td>Yes</td><td>No</td><td>Yes</td></tr>
<tr><td>Best for</td><td>One small folder</td><td>Technical users</td><td>Whole folders or an entire drive</td></tr>
</table></div>

<h2>Where duplicates usually hide</h2>
<ul>
<li><strong>Downloads</strong>: the same file downloaded twice becomes <code>file (1).pdf</code>.</li>
<li><strong>Phone backups</strong>: importing the same iPhone or Android photos more than once. See <a href="/delete-duplicate-photos-windows-11/">how to delete duplicate photos</a>.</li>
<li><strong>Email and messages</strong>: the same attachment or video saved more than once.</li>
<li><strong>Old PC copies</strong>: a folder copied from an old laptop "just in case".</li>
<li><strong>Cloud sync folders</strong>: a OneDrive, Google Drive, Dropbox or iCloud folder sitting next to a manual copy of the same files.</li>
</ul>

<h2>Common questions</h2>
<h3>Does Windows 11 have a duplicate file finder?</h3>
<p>No. Windows 11 has Storage Sense and Disk Cleanup, but neither looks for duplicate personal files. You need File Explorer search, PowerShell or a separate app such as FileSweep, which has a free scan.</p>
<h3>Is it safe to delete duplicate files?</h3>
<p>It is safe to delete true copies of your own files (photos, videos, documents) as long as you keep one. Don't delete duplicates inside Windows or program folders. Deleting to the Recycle Bin first lets you undo a mistake.</p>
<h3>Will deleting duplicates make my PC faster?</h3>
<p>Usually not by itself. It frees disk space. A nearly full drive can cause problems with updates and new files, so the space helps, but duplicates are not a speed problem in themselves.</p>
""",
 "faq":[("Does Windows 11 have a duplicate file finder?","No. Windows 11 has Storage Sense and Disk Cleanup, but neither looks for duplicate personal files. You need File Explorer search, PowerShell or a separate app such as FileSweep, which has a free scan."),
        ("Is it safe to delete duplicate files?","It is safe to delete true copies of your own files (photos, videos, documents) as long as you keep one. Don't delete duplicates inside Windows or program folders. Deleting to the Recycle Bin first lets you undo a mistake."),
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
<p>برامج البحث العامة تعرض قوائم طويلة من الملفات المتطابقة وتترك كل قرار لك. <a href="/ar/best-duplicate-file-finder-windows/">شاهد المقارنة</a>.</p>
<p><strong>FileSweep</strong> (تطبيقنا) مصمم لمن يريد البساطة والأمان:</p>
<ul>
<li><strong>فحص المساحة المجاني</strong> يفحص أي مجلد أو القرص كاملًا ويعرض كم تأخذ النسخ من المساحة، مجانًا.</li>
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
<li><strong>نسخ صور الجوال</strong>: نقل الصور من الجوال إلى الكمبيوتر أكثر من مرة. شاهد <a href="/ar/delete-duplicate-photos-windows-11/">طريقة حذف الصور المكررة</a>.</li>
<li><strong>واتساب وتيليجرام على الكمبيوتر</strong>: نفس الفيديو محفوظ من عدة محادثات.</li>
<li><strong>نسخ الجهاز القديم</strong>: مجلد نُقل من اللابتوب القديم «احتياطًا».</li>
<li><strong>مجلدات المزامنة</strong>: مجلد OneDrive أو Google Drive بجانب نسخة يدوية من نفس الملفات.</li>
</ul>

<h2>أسئلة شائعة</h2>
<h3>هل في ويندوز 11 أداة للبحث عن الملفات المكررة؟</h3>
<p>لا. في ويندوز 11 «استشعار التخزين» و«تنظيف القرص»، لكن لا أحد منهما يبحث عن الملفات الشخصية المكررة. تحتاج إلى بحث مستكشف الملفات أو PowerShell أو تطبيق منفصل مثل FileSweep وفحصه مجاني.</p>
<h3>هل حذف الملفات المكررة آمن؟</h3>
<p>حذف النسخ الحقيقية من ملفاتك الشخصية (صور، فيديو، مستندات) آمن ما دمت تحتفظ بنسخة واحدة. لا تحذف المكررات داخل مجلدات ويندوز أو البرامج. الحذف إلى سلة المحذوفات أولًا يسمح لك بالتراجع عن الخطأ.</p>
<h3>هل حذف المكررات يسرّع الكمبيوتر؟</h3>
<p>غالبًا لا بحد ذاته. هو يوفّر مساحة على القرص. القرص الممتلئ تقريبًا قد يسبب مشاكل في التحديثات وحفظ الملفات الجديدة، فالمساحة مفيدة، لكن المكررات ليست سببًا للبطء بحد ذاتها.</p>
""",
 "faq":[("هل في ويندوز 11 أداة للبحث عن الملفات المكررة؟","لا. في ويندوز 11 «استشعار التخزين» و«تنظيف القرص»، لكن لا أحد منهما يبحث عن الملفات الشخصية المكررة. تحتاج إلى بحث مستكشف الملفات أو PowerShell أو تطبيق منفصل مثل FileSweep وفحصه مجاني."),
        ("هل حذف الملفات المكررة آمن؟","حذف النسخ الحقيقية من ملفاتك الشخصية آمن ما دمت تحتفظ بنسخة واحدة. لا تحذف المكررات داخل مجلدات ويندوز أو البرامج. الحذف إلى سلة المحذوفات أولًا يسمح لك بالتراجع."),
        ("هل حذف المكررات يسرّع الكمبيوتر؟","غالبًا لا بحد ذاته. هو يوفّر مساحة على القرص، والقرص الممتلئ قد يسبب مشاكل في التحديثات، لكن المكررات ليست سببًا للبطء بحد ذاتها.")]},
})

# ---------------------------------------------------------------- Photos how-to
# Screenshots are crops of one real scan (listings/screenshot-scan-4.1gb.png). Steps use the app's own button names.
PHOTO_FAQ_EN = [
 ("Does Windows 11 have a duplicate photo finder?", "Not built in. File Explorer can sort photos by name and size, but it doesn't check whether two pictures are the same file. FileSweep does that check for you, and scanning is free."),
 ("Can FileSweep find photos that look similar?", "No. FileSweep finds exact copies only, even when the file names are different. Two shots of the same scene, an edited version or a resized version are different files, so FileSweep leaves them alone."),
 ("Will I lose photo quality if I delete duplicates?", "No. An exact copy has the same content as the original, down to the last byte, so the photo you keep has the same quality."),
 ("What if I delete the wrong photo?", "FileSweep moves copies to the Recycle Bin and never permanently deletes them. Open the Recycle Bin, right-click the photo and choose Restore."),
 ("Are my photos uploaded anywhere?", "No. The scan runs on your PC. FileSweep doesn't send your file names or results anywhere."),
 ("Is it free?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee."),
]
PHOTO_FAQ_AR = [
 ("هل في ويندوز 11 أداة لحذف الصور المكررة؟", "لا توجد أداة مدمجة. مستكشف الملفات يرتب الصور حسب الاسم والحجم، لكنه لا يتحقق هل الصورتان ملف واحد فعلًا. FileSweep يقوم بهذا التحقق عنك، والفحص مجاني."),
 ("هل يجد FileSweep الصور المتشابهة؟", "لا. FileSweep يجد النسخ المطابقة تمامًا فقط، حتى لو اختلفت أسماؤها. لقطتان لنفس المشهد، أو صورة معدّلة، أو صورة بحجم أصغر هي ملفات مختلفة، لذلك لا يقترح حذفها."),
 ("هل تقل جودة صوري إذا حذفت المكرر؟", "لا. النسخة المطابقة لها نفس محتوى الأصل بالكامل، فالصورة التي تبقى عندك بنفس الجودة."),
 ("ماذا لو حذفت صورة بالخطأ؟", "FileSweep ينقل النسخ إلى سلة المحذوفات ولا يحذفها نهائيًا. افتح سلة المحذوفات، واضغط على الصورة بالزر الأيمن، ثم اختر «استعادة»."),
 ("هل تُرفع صوري إلى الإنترنت؟", "لا. الفحص يجري على جهازك، ولا يرسل FileSweep أسماء ملفاتك أو النتائج إلى أي مكان."),
 ("هل هو مجاني؟", "الفحص مجاني بلا حد زمني، ويمكنك حذف 10 ملفات مجانًا. التنظيف غير المحدود بدفعة واحدة: 14.99 دولار لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا."),
]
def faq_html(faq):
    return "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in faq)

PHOTO_PS = r"""<pre><code>Get-ChildItem ([Environment]::GetFolderPath('MyPictures')) -Recurse -File -Include *.jpg,*.jpeg,*.png,*.heic |
  Group-Object Length | Where-Object Count -gt 1 | ForEach-Object { $_.Group } |
  Get-FileHash | Group-Object Hash | Where-Object Count -gt 1 |
  ForEach-Object { $_.Group.Path; "" }</code></pre>"""

PAGES.append({"slug":"delete-duplicate-photos-windows-11", "kind":"howto",
"en": {"title":"How to Delete Duplicate Photos in Windows 11 Safely",
 "desc":"Delete duplicate photos in Windows 11 without losing an original. Scan free with FileSweep, see which copy is safe to remove, and undo from the Recycle Bin.",
 "h1":"How to delete duplicate photos in Windows 11", "mod":"2026-12-24", "pub":"2026-12-22",
 "cta_t":"Find your duplicate photos, free",
 "cta_p":"Scan your Pictures folder or the entire drive and see every exact copy and the space it takes. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">The fastest safe way is to scan your Pictures folder with <strong>FileSweep</strong>. It finds exact copies of your photos even when the names are different, shows which one is the original, and moves only the copies you choose to the Recycle Bin. Scanning is free.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Delete duplicate photos with FileSweep</h2>
<ol>
<li><strong>Choose where to look.</strong> Open FileSweep, click <strong>Browse</strong> and pick your <strong>Pictures</strong> folder. If your photos are spread around, pick the entire drive.</li>
<li><strong>Click Scan for Duplicates.</strong> FileSweep compares what's inside the files, not only their names.</li>
<li><strong>Show photos only.</strong> Set <strong>Type</strong> to <strong>Images</strong>. The copies that waste the most space are at the top.</li>
<li><strong>Click any photo to see why it's a copy.</strong> The panel on the side tells you if it's safe to remove and where the original is kept.</li>
<li><strong>Check the boxes next to the copies and click Move selected to Recycle Bin.</strong> The original stays where it is.</li>
</ol>
<figure class="narrow"><img src="/img/guide-photos-list.webp" width="782" height="545" loading="lazy" alt="FileSweep results filtered to Images: one original and its copies, some saved under different file names">
<figcaption>A real FileSweep scan filtered to images. The same picture was saved under different names, and FileSweep still grouped the copies.</figcaption></figure>
<p>You can remove 10 files free to try it. If you have more to clean, unlimited cleaning is <strong>a one-time $14.99</strong>, with no subscription.</p>

<h2>How do you know which photo to keep?</h2>
<p>You don't have to guess. For every copy, FileSweep answers one question: <em>is it safe to remove this file?</em> It shows that the content is the same, which file is the original and why. It checks the file again at the moment you clean.</p>
<figure class="narrow"><img src="/img/guide-photos-safe.webp" width="680" height="600" loading="lazy" alt="FileSweep panel saying Safe to remove, with same content, same size and original is kept">
<figcaption>The answer FileSweep gives for each copy.</figcaption></figure>

<h2>Which duplicate photos does it find?</h2>
<p>FileSweep looks for <strong>exact copies</strong>. That is what makes it safe: it never suggests deleting a photo just because it looks like another one.</p>
<div class="tw"><table class="slim">
<tr><th>Your photos</th><th>Does FileSweep list them?</th></tr>
<tr><td>The same photo in two folders</td><td><strong>Yes</strong></td></tr>
<tr><td>The same photo with another name, such as <code>IMG_2041.jpg</code> and <code>Wedding.jpg</code></td><td><strong>Yes</strong></td></tr>
<tr><td>Phone photos copied to the PC twice</td><td><strong>Yes</strong>, when the files are identical</td></tr>
<tr><td>An iPhone photo saved once as HEIC and once as JPG</td><td>No, those are two different files</td></tr>
<tr><td>A photo and the smaller version someone texted you</td><td>No, the app made a different file</td></tr>
<tr><td>A photo and its edited or cropped version</td><td>No, both are kept</td></tr>
<tr><td>Several shots of the same moment</td><td>No, choosing the best one is up to you</td></tr>
</table></div>

<h2>Before you delete any photo</h2>
<ul>
<li><strong>Check if the folder syncs with OneDrive.</strong> Windows 11 may keep Pictures in OneDrive. Deleting a synced photo on your PC also removes it from OneDrive and your other devices. With a personal account you can restore it from the OneDrive recycle bin for 30 days.</li>
<li><strong>Keep a backup of photos you can't replace.</strong> A second copy on an external drive is a backup, not clutter. Don't clean it away.</li>
<li><strong>Look before you empty the Recycle Bin.</strong> The space comes back only when you empty it, so check your albums first.</li>
</ul>

<h2>Can you do it manually?</h2>
<p>Yes, for a small folder. Here are two ways that don't need a download.</p>
<h3>File Explorer</h3>
<ol>
<li>Open the <strong>Pictures</strong> folder and type <code>-&nbsp;Copy</code> in the search box. Then try <code>(1)</code>.</li>
<li>Choose <strong>View</strong>, then <strong>Details</strong>, and click the <strong>Size</strong> column.</li>
<li>Open the photos that have the same size, compare them by eye, and delete the extra one.</li>
</ol>
<p class="muted">This misses copies with different names, and you have to open every pair yourself.</p>
<h3>PowerShell</h3>
<p>Open <strong>Windows PowerShell</strong> from Start and paste this. It lists identical photos in your Pictures folder and deletes nothing.</p>
""" + PHOTO_PS + r"""
<p class="muted">Each block of lines is one photo and its copies. It doesn't say which is the original, and you delete each copy by hand. Photos stored only in OneDrive may be downloaded so they can be read.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>File Explorer</th><th>PowerShell</th></tr>
<tr><td>Finds copies with different names</td><td><strong>Yes</strong></td><td>No</td><td>Yes</td></tr>
<tr><td>Shows which photo is the original</td><td><strong>Yes, and why</strong></td><td>No</td><td>No</td></tr>
<tr><td>Shows the space you get back</td><td><strong>Yes</strong></td><td>No</td><td>No</td></tr>
<tr><td>Removing the copies</td><td><strong>All at once, to the Recycle Bin</strong></td><td>By hand</td><td>By hand</td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then a one-time $14.99</td><td>Free</td><td>Free</td></tr>
</table></div>

<h2>Where do duplicate photos come from?</h2>
<ul>
<li><strong>Phone imports:</strong> you copied your entire iPhone or Android camera roll again instead of just the new photos.</li>
<li><strong>Downloads:</strong> the same picture saved twice becomes <code>photo (1).jpg</code>.</li>
<li><strong>An old laptop:</strong> its Pictures folder was copied over "just in case".</li>
<li><strong>Albums made by copying:</strong> one photo sits in the main folder and again in "Best of 2025".</li>
</ul>
<p>Copies of videos and documents pile up the same way. See <a href="/find-duplicate-files-windows-11/">how to find all duplicate files in Windows 11</a>.</p>

<h2>Common questions</h2>
""" + faq_html(PHOTO_FAQ_EN),
 "faq":PHOTO_FAQ_EN},
"ar": {"title":"حذف الصور المكررة في ويندوز 11 بأمان وبفحص مجاني",
 "desc":"طريقة حذف الصور المكررة من الكمبيوتر في ويندوز 11 دون أن تفقد الأصل. افحص مجانًا مع FileSweep، واعرف أي نسخة حذفها آمن، وتراجع من سلة المحذوفات.",
 "h1":"طريقة حذف الصور المكررة في ويندوز 11", "mod":"2026-12-22", "pub":"2026-12-22",
 "cta_t":"اعرف صورك المكررة الآن، مجانًا",
 "cta_p":"افحص مجلد الصور أو القرص كاملًا، وشاهد كل نسخة مطابقة والمساحة التي تأخذها. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
 "body":r"""
<p class="lead">أسرع طريقة آمنة هي فحص مجلد الصور ببرنامج <strong>FileSweep</strong>. يجد النسخ المطابقة من صورك حتى لو اختلفت أسماؤها، ويوضح لك أيها الأصل، ولا ينقل إلى سلة المحذوفات إلا النسخ التي تختارها. والفحص مجاني.</p>
<p><a class="btn" href="/?lang=ar" data-cta="1">حمّل FileSweep مجانًا</a></p>

<h2>احذف الصور المكررة باستخدام FileSweep</h2>
<ol>
<li><strong>اختر مكان البحث.</strong> افتح FileSweep واضغط زر الاستعراض (Browse)، ثم اختر مجلد <strong>الصور</strong>. وإن كانت صورك موزعة في أكثر من مكان، فاختر القرص كاملًا.</li>
<li><strong>ابدأ الفحص (Scan for Duplicates).</strong> يقارن FileSweep محتوى الملفات نفسها، لا أسماءها فقط.</li>
<li><strong>اعرض الصور فقط.</strong> من قائمة النوع (Type) اختر الصور (Images). النسخ التي تهدر أكبر مساحة تظهر في الأعلى.</li>
<li><strong>اضغط على أي صورة لتعرف لماذا هي نسخة.</strong> تخبرك اللوحة الجانبية هل حذفها آمن وأين يوجد الأصل.</li>
<li><strong>حدّد النسخ وانقلها إلى سلة المحذوفات (Move selected to Recycle Bin).</strong> ويبقى الأصل في مكانه.</li>
</ol>
<figure class="narrow"><img src="/img/guide-photos-list.webp" width="782" height="545" loading="lazy" alt="نتائج FileSweep بعد اختيار الصور فقط: صورة أصلية ونسخها، وبعضها محفوظ بأسماء مختلفة">
<figcaption>فحص حقيقي في FileSweep بعد اختيار الصور فقط. الصورة نفسها محفوظة بأسماء مختلفة، ومع ذلك جمع FileSweep نسخها معًا. الواجهة في الصورة بالإنجليزية، والبرنامج يدعم العربية.</figcaption></figure>
<p>يمكنك حذف 10 ملفات مجانًا للتجربة. وإن كان عندك أكثر، فالتنظيف غير المحدود <strong>بـ14.99 دولار مرة واحدة</strong>، بدون اشتراك.</p>

<h2>كيف تعرف أي صورة تحتفظ بها؟</h2>
<p>لا تحتاج إلى التخمين. لكل نسخة يجيبك FileSweep عن سؤال واحد: <em>هل حذف هذا الملف آمن؟</em> ويبيّن لك أن المحتوى متطابق، وأي ملف هو الأصل ولماذا. ثم يعيد التحقق من الملف لحظة التنظيف.</p>
<figure class="narrow"><img src="/img/guide-photos-safe.webp" width="680" height="600" loading="lazy" alt="لوحة في FileSweep توضح أن حذف النسخة آمن لأن المحتوى والحجم متطابقان والأصل محفوظ">
<figcaption>الإجابة التي يعطيك إياها FileSweep عن كل نسخة: «آمن للحذف»، والمحتوى نفسه، والحجم نفسه، والأصل محفوظ.</figcaption></figure>

<h2>ما الصور المكررة التي يجدها؟</h2>
<p>يبحث FileSweep عن <strong>النسخ المطابقة تمامًا</strong>. وهذا سبب أمانه: لا يقترح عليك حذف صورة لمجرد أنها تشبه صورة أخرى.</p>
<div class="tw"><table class="slim">
<tr><th>صورك</th><th>هل يعرضها FileSweep؟</th></tr>
<tr><td>الصورة نفسها في مجلدين</td><td><strong>نعم</strong></td></tr>
<tr><td>الصورة نفسها باسم آخر، مثل <code>IMG_2041.jpg</code> و<code>Wedding.jpg</code></td><td><strong>نعم</strong></td></tr>
<tr><td>صور الجوال المنقولة إلى الكمبيوتر مرتين</td><td><strong>نعم</strong>، ما دامت الملفات متطابقة</td></tr>
<tr><td>صورة ونسختها الأصغر من تطبيق محادثة</td><td>لا، لأن التطبيق أنشأ ملفًا مختلفًا</td></tr>
<tr><td>صورة ونسختها المعدّلة أو المقصوصة</td><td>لا، تبقى الاثنتان</td></tr>
<tr><td>عدة لقطات للحظة نفسها</td><td>لا، اختيار الأجمل يعود لك</td></tr>
</table></div>

<h2>قبل أن تحذف أي صورة</h2>
<ul>
<li><strong>تأكد هل المجلد متزامن مع OneDrive.</strong> قد يحفظ ويندوز 11 مجلد الصور داخل OneDrive. وحذف صورة متزامنة من الكمبيوتر يحذفها أيضًا من OneDrive ومن أجهزتك الأخرى. في الحساب الشخصي يمكنك استعادتها من سلة محذوفات OneDrive خلال 30 يومًا.</li>
<li><strong>احتفظ بنسخة احتياطية من الصور التي لا تُعوَّض.</strong> النسخة الثانية على قرص خارجي هي نسخة احتياطية وليست فوضى، فلا تحذفها.</li>
<li><strong>راجع قبل أن تفرغ سلة المحذوفات.</strong> المساحة لا ترجع إلا بعد تفريغها، فألقِ نظرة على ألبوماتك أولًا.</li>
</ul>

<h2>هل يمكنك حذفها يدويًا؟</h2>
<p>نعم، إن كان المجلد صغيرًا. هاتان طريقتان لا تحتاجان إلى تنزيل أي شيء.</p>
<h3>مستكشف الملفات</h3>
<ol>
<li>افتح مجلد <strong>الصور</strong> واكتب في مربع البحث <code>نسخة</code> أو <code dir="ltr">- Copy</code>، ثم جرّب <code>(1)</code>.</li>
<li>من قائمة <strong>عرض</strong> اختر <strong>التفاصيل</strong>، ثم اضغط على عمود <strong>الحجم</strong>.</li>
<li>افتح الصور التي لها الحجم نفسه، وقارنها بعينك، ثم احذف الزائدة.</li>
</ol>
<p class="muted">هذه الطريقة لا تجد النسخ ذات الأسماء المختلفة، وعليك فتح كل صورتين بنفسك.</p>
<h3>أمر PowerShell</h3>
<p>افتح <strong>Windows PowerShell</strong> من قائمة «ابدأ» والصق هذا الأمر. يعرض الصور المتطابقة في مجلد الصور ولا يحذف شيئًا.</p>
""" + PHOTO_PS + r"""
<p class="muted">كل مجموعة أسطر هي صورة واحدة ونسخها. لا يحدد الأمر أيها الأصل، وتحذف كل نسخة بنفسك. وقد تُنزَّل الصور المحفوظة في OneDrive فقط حتى تمكن قراءتها.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>مستكشف الملفات</th><th>PowerShell</th></tr>
<tr><td>يجد النسخ ذات الأسماء المختلفة</td><td><strong>نعم</strong></td><td>لا</td><td>نعم</td></tr>
<tr><td>يوضح أي صورة هي الأصل</td><td><strong>نعم، مع السبب</strong></td><td>لا</td><td>لا</td></tr>
<tr><td>يعرض المساحة التي تستعيدها</td><td><strong>نعم</strong></td><td>لا</td><td>لا</td></tr>
<tr><td>حذف النسخ</td><td><strong>دفعة واحدة إلى سلة المحذوفات</strong></td><td>يدويًا</td><td>يدويًا</td></tr>
<tr><td>التكلفة</td><td>الفحص وحذف 10 ملفات مجانًا، ثم 14.99 دولار مرة واحدة</td><td>مجاني</td><td>مجاني</td></tr>
</table></div>

<h2>من أين تأتي الصور المكررة؟</h2>
<ul>
<li><strong>نقل صور الجوال:</strong> نسخت مجلد الكاميرا كاملًا مرة ثانية بدل الصور الجديدة فقط.</li>
<li><strong>التنزيلات:</strong> الصورة التي حفظتها مرتين تصبح <code>photo (1).jpg</code>.</li>
<li><strong>اللابتوب القديم:</strong> نُقل مجلد صوره كاملًا «احتياطًا».</li>
<li><strong>ألبومات صُنعت بالنسخ:</strong> الصورة في المجلد الرئيسي، ومرة ثانية في «أجمل صور 2025».</li>
</ul>
<p>نسخ الفيديو والمستندات تتراكم بالطريقة نفسها. شاهد <a href="/ar/find-duplicate-files-windows-11/">طريقة البحث عن كل الملفات المكررة في ويندوز 11</a>.</p>

<h2>أسئلة شائعة</h2>
""" + faq_html(PHOTO_FAQ_AR),
 "faq":PHOTO_FAQ_AR},
})

# ---------------------------------------------------------------- C drive full how-to (24 Dec 2026)
CDRIVE_FAQ_EN = [
 ("Why is my C drive full when I haven't installed anything?", "Windows updates, temporary files, the Downloads folder and copies of the same files pile up over time. Copies are easy to miss because they hide under different names in different folders. FileSweep's Free Space Check shows how much space they take."),
 ("Is it safe to delete duplicate files on the C drive?", "Yes, when only one copy is removed and the original stays. FileSweep keeps one copy of every file, checks each file again at the moment you clean, and moves copies to the Recycle Bin, so you can restore any of them. Files Windows protects are shown as read-only and are never removed."),
 ("How much space will I get back?", "It depends on the PC. On one real PC, FileSweep found 4.1 GB in 10,345 duplicate files on the C drive. Run the free scan to see your own number before you pay anything."),
 ("Should I buy a bigger drive?", "Clean first. A free scan and Windows' own cleanup often give back enough space. If the drive is still full after that, a bigger drive is the right fix."),
 ("Is FileSweep free?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee."),
]
CDRIVE_FAQ_AR = [
 ("لماذا امتلأ القرص C مع أني لم أثبّت شيئًا جديدًا؟", "تحديثات ويندوز والملفات المؤقتة ومجلد التنزيلات ونسخ الملفات نفسها تتراكم مع الوقت. والنسخ المكررة يسهل أن تفوتك لأنها تختبئ بأسماء مختلفة في مجلدات مختلفة. فحص المساحة المجاني في FileSweep يوضح لك كم تأخذ."),
 ("هل حذف الملفات المكررة من القرص C آمن؟", "نعم، ما دام الحذف للنسخة فقط ويبقى الأصل. FileSweep يحتفظ بنسخة واحدة من كل ملف، ويعيد التحقق من الملف لحظة التنظيف، وينقل النسخ إلى سلة المحذوفات فتستطيع استعادة أي منها. والملفات التي يحميها ويندوز تظهر للقراءة فقط ولا تُحذف أبدًا."),
 ("كم مساحة سأستعيد؟", "يختلف من جهاز لآخر. على جهاز حقيقي واحد وجد FileSweep مساحة 4.1 جيجابايت في 10,345 ملفًا مكررًا على القرص C. شغّل الفحص المجاني لترى رقمك أنت قبل أن تدفع أي شيء."),
 ("هل أشتري قرصًا أكبر؟", "نظّف أولًا. الفحص المجاني وأدوات التنظيف في ويندوز كثيرًا ما تعيد مساحة كافية. وإن بقي القرص ممتلئًا بعدها، فالقرص الأكبر هو الحل الصحيح."),
 ("هل FileSweep مجاني؟", "الفحص مجاني بلا حد زمني، ويمكنك حذف 10 ملفات مجانًا. التنظيف غير المحدود بدفعة واحدة: 14.99 دولار لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا."),
]

PAGES.append({"slug":"c-drive-full-windows-11", "kind":"howto",
"en": {"title":"C Drive Full in Windows 11? Free Up Space Safely (Free Scan)",
 "desc":"C drive full in Windows 11? See how much space duplicate files take with FileSweep's free scan, remove the copies safely, then use Windows' own cleanup.",
 "h1":"C drive full in Windows 11? How to free up space safely", "mod":"2026-12-24", "pub":"2026-12-24",
 "cta_t":"See what is filling your C drive, free",
 "cta_p":"FileSweep's Free Space Check scans the entire C drive and shows every exact copy and the space you get back. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">Before you buy a bigger hard drive or SSD, find out how much of your C drive is copies of the same files. <strong>FileSweep</strong> scans the entire drive for free, shows the space you can get back, and removes only the copies you choose. The original of every file stays.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Step 1: See how much space duplicates take</h2>
<ol>
<li><strong>Open FileSweep and type <code>C:/</code></strong> in the Folder box, or click <strong>Browse</strong> and pick the C drive.</li>
<li><strong>Click Scan for Duplicates.</strong> FileSweep compares what's inside the files, so it finds copies even when the names are different.</li>
<li><strong>Read the Recoverable space number.</strong> That is how much you get back by keeping one copy of each file.</li>
</ol>
<figure><img src="/img/guide-cdrive-scan.webp" width="1200" height="191" loading="lazy" alt="FileSweep scan of the C drive: 49,160 files scanned, 10,345 duplicate files, 4.1 GB recoverable space">
<figcaption>A real FileSweep scan of the C drive on one PC: 10,345 duplicate files and 4.1 GB to get back. Your number will be different.</figcaption></figure>

<h2>Step 2: Remove the copies safely</h2>
<ol>
<li><strong>Sort by Recoverable space</strong> so the copies that waste the most are at the top.</li>
<li><strong>Click any file to see why it's a copy.</strong> FileSweep tells you if it's safe to remove and where the original is kept.</li>
<li><strong>Click Select all duplicates</strong>, or check only the ones you want.</li>
<li><strong>Click Move selected to Recycle Bin.</strong> FileSweep checks each file once more first. Then empty the Recycle Bin to get the space back.</li>
</ol>
<p>Files that Windows protects are marked read-only and are never moved. You can remove 10 files free to try it. Unlimited cleaning is <strong>a one-time $14.99</strong>, with no subscription.</p>

<h2>Step 3: Use Windows' own cleanup</h2>
<p>Windows 11 can clear the files it makes itself. Do this after removing duplicates.</p>
<ol>
<li>Open <strong>Settings</strong>, then <strong>System</strong>, then <strong>Storage</strong>.</li>
<li>Choose <strong>Cleanup recommendations</strong> and look at temporary files, large unused files and apps you no longer use.</li>
<li>Turn on <strong>Storage Sense</strong> so Windows empties temporary files and the Recycle Bin by itself.</li>
</ol>
<p class="muted">Leave the Downloads box unchecked in Temporary files unless you have checked the folder. Windows deletes everything in it.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>Windows Storage settings</th></tr>
<tr><td>Finds copies of your own files</td><td><strong>Yes, even with different names</strong></td><td>No</td></tr>
<tr><td>Shows the space you get back before cleaning</td><td><strong>Yes</strong></td><td>For temporary files only</td></tr>
<tr><td>Keeps the original of every file</td><td><strong>Yes, and says why</strong></td><td>Not applicable</td></tr>
<tr><td>Clears update and temporary files</td><td>No</td><td><strong>Yes</strong></td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then a one-time $14.99</td><td>Free</td></tr>
</table></div>
<p>The two work well together: Windows clears its own leftovers, and FileSweep clears the copies of your photos, videos and documents.</p>

<h2>Where does the space go?</h2>
<ul>
<li><strong>The same files in many places:</strong> a folder copied to the Desktop "just in case", phone photos imported twice, work files saved again under a new name.</li>
<li><strong>Downloads:</strong> installers and files downloaded more than once, such as <code>report (1).pdf</code>.</li>
<li><strong>Old PC backups:</strong> a whole old laptop copied into one folder.</li>
<li><strong>Windows itself:</strong> update files and temporary files, which Step 3 clears.</li>
</ul>
<p>For photos only, see <a href="/delete-duplicate-photos-windows-11/">how to delete duplicate photos in Windows 11</a>.</p>

<h2>Common questions</h2>
""" + faq_html(CDRIVE_FAQ_EN),
 "faq":CDRIVE_FAQ_EN},
"ar": {"title":"القرص C ممتلئ في ويندوز 11؟ وفّر المساحة بأمان (فحص مجاني)",
 "desc":"امتلأ القرص C في ويندوز 11؟ اعرف كم تأخذ الملفات المكررة بفحص FileSweep المجاني، واحذف النسخ بأمان، ثم استخدم أدوات التنظيف في ويندوز.",
 "h1":"القرص C ممتلئ في ويندوز 11؟ طريقة توفير المساحة بأمان", "mod":"2026-12-24", "pub":"2026-12-24",
 "cta_t":"اعرف ما الذي يملأ القرص C، مجانًا",
 "cta_p":"فحص المساحة المجاني في FileSweep يفحص القرص C كاملًا ويعرض كل نسخة مطابقة والمساحة التي تستعيدها. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
 "body":r"""
<p class="lead">قبل أن تشتري قرصًا أكبر، اعرف كم من القرص C عبارة عن نسخ من الملفات نفسها. <strong>FileSweep</strong> يفحص القرص كاملًا مجانًا، ويعرض المساحة التي تستعيدها، ولا يحذف إلا النسخ التي تختارها. ويبقى الأصل من كل ملف.</p>
<p><a class="btn" href="/?lang=ar" data-cta="1">حمّل FileSweep مجانًا</a></p>

<h2>الخطوة 1: اعرف كم تأخذ الملفات المكررة</h2>
<ol>
<li><strong>افتح FileSweep واكتب <code dir="ltr">C:/</code></strong> في خانة المجلد (Folder)، أو اضغط زر الاستعراض (Browse) واختر القرص C.</li>
<li><strong>ابدأ الفحص (Scan for Duplicates).</strong> يقارن FileSweep محتوى الملفات نفسها، فيجد النسخ حتى لو اختلفت أسماؤها.</li>
<li><strong>انظر إلى رقم المساحة القابلة للاستعادة (Recoverable space).</strong> هذه هي المساحة التي ترجع لك إذا احتفظت بنسخة واحدة من كل ملف.</li>
</ol>
<figure><img src="/img/guide-cdrive-scan.webp" width="1200" height="191" loading="lazy" alt="فحص FileSweep للقرص C: فحص 49,160 ملفًا، و10,345 ملفًا مكررًا، و4.1 جيجابايت قابلة للاستعادة">
<figcaption>فحص حقيقي في FileSweep للقرص C على جهاز واحد: 10,345 ملفًا مكررًا و4.1 جيجابايت يمكن استعادتها. رقمك سيكون مختلفًا. الواجهة في الصورة بالإنجليزية، والبرنامج يدعم العربية.</figcaption></figure>

<h2>الخطوة 2: احذف النسخ بأمان</h2>
<ol>
<li><strong>رتّب حسب المساحة القابلة للاستعادة (Recoverable space)</strong> لتظهر النسخ التي تهدر أكبر مساحة في الأعلى.</li>
<li><strong>اضغط على أي ملف لتعرف لماذا هو نسخة.</strong> يخبرك FileSweep هل حذفه آمن وأين يوجد الأصل.</li>
<li><strong>اضغط تحديد كل النسخ (Select all duplicates)</strong>، أو حدّد ما تريده فقط.</li>
<li><strong>انقلها إلى سلة المحذوفات (Move selected to Recycle Bin).</strong> يتحقق FileSweep من كل ملف مرة أخيرة قبل النقل. ثم أفرغ سلة المحذوفات لتستعيد المساحة.</li>
</ol>
<p>الملفات التي يحميها ويندوز تظهر للقراءة فقط ولا تُنقل أبدًا. يمكنك حذف 10 ملفات مجانًا للتجربة. والتنظيف غير المحدود <strong>بـ14.99 دولار مرة واحدة</strong>، بدون اشتراك.</p>

<h2>الخطوة 3: استخدم أدوات التنظيف في ويندوز</h2>
<p>ويندوز 11 يستطيع حذف الملفات التي ينشئها بنفسه. افعل هذا بعد حذف الملفات المكررة.</p>
<ol>
<li>افتح <strong>الإعدادات</strong>، ثم <strong>النظام</strong>، ثم <strong>التخزين</strong>.</li>
<li>اختر <strong>توصيات التنظيف</strong> وراجع الملفات المؤقتة والملفات الكبيرة غير المستخدمة والتطبيقات التي لم تعد تحتاجها.</li>
<li>شغّل <strong>استشعار التخزين</strong> ليحذف ويندوز الملفات المؤقتة ويفرغ سلة المحذوفات تلقائيًا.</li>
</ol>
<p class="muted">لا تحدد خيار «التنزيلات» في الملفات المؤقتة إلا بعد مراجعة المجلد، لأن ويندوز يحذف كل ما فيه.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>إعدادات التخزين في ويندوز</th></tr>
<tr><td>يجد نسخ ملفاتك أنت</td><td><strong>نعم، حتى لو اختلفت الأسماء</strong></td><td>لا</td></tr>
<tr><td>يعرض المساحة قبل التنظيف</td><td><strong>نعم</strong></td><td>للملفات المؤقتة فقط</td></tr>
<tr><td>يحتفظ بالأصل من كل ملف</td><td><strong>نعم، مع السبب</strong></td><td>لا ينطبق</td></tr>
<tr><td>يحذف ملفات التحديثات والملفات المؤقتة</td><td>لا</td><td><strong>نعم</strong></td></tr>
<tr><td>التكلفة</td><td>الفحص وحذف 10 ملفات مجانًا، ثم 14.99 دولار مرة واحدة</td><td>مجاني</td></tr>
</table></div>
<p>الاثنان يكمل أحدهما الآخر: ويندوز يحذف مخلفاته، وFileSweep يحذف نسخ صورك وفيديوهاتك ومستنداتك.</p>

<h2>أين تذهب المساحة؟</h2>
<ul>
<li><strong>الملفات نفسها في أماكن كثيرة:</strong> مجلد نُسخ إلى سطح المكتب «احتياطًا»، وصور جوال نُقلت مرتين، وملفات عمل حُفظت مرة ثانية باسم جديد.</li>
<li><strong>التنزيلات:</strong> برامج تثبيت وملفات نُزّلت أكثر من مرة، مثل <code>report (1).pdf</code>.</li>
<li><strong>نسخ الأجهزة القديمة:</strong> لابتوب قديم كامل نُسخ في مجلد واحد.</li>
<li><strong>ويندوز نفسه:</strong> ملفات التحديثات والملفات المؤقتة، وتحذفها الخطوة 3.</li>
</ul>
<p>للصور فقط، شاهد <a href="/ar/delete-duplicate-photos-windows-11/">طريقة حذف الصور المكررة في ويندوز 11</a>.</p>

<h2>أسئلة شائعة</h2>
""" + faq_html(CDRIVE_FAQ_AR),
 "faq":CDRIVE_FAQ_AR},
})

# ---------------------------------------------------------------- External drive how-to (25 Dec 2026, English written first for US readers)
EXT_FAQ_EN = [
 ("Can FileSweep scan an external hard drive?", "Yes. Plug the drive in, press Browse and pick its drive letter, like E:. FileSweep scans external hard drives, SSDs and USB flash drives the same way it scans your C: drive. The scan is free."),
 ("Does it find duplicates between my PC and my backup drive?", "FileSweep scans one folder or drive at a time, so it finds the copies inside that drive. That's on purpose: a file that exists on your PC and on your backup drive is a backup, not clutter, and you should keep both."),
 ("What happens to files I remove from a flash drive?", "External hard drives formatted as NTFS usually have their own Recycle Bin. Many USB flash drives and SD cards don't, so Windows may delete files from them right away. On those, check the list before you clean."),
 ("Will cleaning duplicates speed up my backups?", "Often, yes. Fewer files means less to copy the next time you back up, and there's more room left on the drive."),
 ("How much does it cost?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]
EXT_FAQ_AR = [
 ("هل يفحص FileSweep القرص الخارجي؟", "نعم. وصّل القرص، واضغط زر الاستعراض (Browse) واختر حرفه، مثل E:. يفحص FileSweep الأقراص الخارجية وأقراص SSD والفلاشات بالطريقة نفسها التي يفحص بها القرص C. والفحص مجاني."),
 ("هل يجد النسخ بين جهازي والقرص الاحتياطي؟", "يفحص FileSweep مجلدًا أو قرصًا واحدًا في كل مرة، فيجد النسخ المكررة داخل ذلك القرص. وهذا مقصود: الملف الموجود على جهازك وعلى القرص الاحتياطي نسخة احتياطية وليس فوضى، فاحتفظ بالاثنين."),
 ("ماذا يحدث للملفات التي أحذفها من الفلاش؟", "الأقراص الخارجية بتنسيق NTFS لها عادةً سلة محذوفات خاصة بها. أما كثير من الفلاشات وبطاقات الذاكرة فليس لها سلة، فقد يحذف ويندوز الملفات منها مباشرة. راجع القائمة جيدًا قبل التنظيف فيها."),
 ("هل يسرّع حذف المكرر النسخ الاحتياطي؟", "غالبًا نعم. ملفات أقل تعني نسخًا أقل في المرة القادمة، ومساحة أكبر متبقية على القرص."),
 ("كم السعر؟", "الفحص مجاني بلا حد زمني، ويمكنك حذف 10 ملفات مجانًا. التنظيف غير المحدود بدفعة واحدة: 14.99 دولار لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا. بدون اشتراك."),
]
EXT_PS = r"""<pre><code>Get-ChildItem E:\ -Recurse -File -ErrorAction SilentlyContinue |
  Group-Object Length | Where-Object Count -gt 1 | ForEach-Object { $_.Group } |
  Get-FileHash | Group-Object Hash | Where-Object Count -gt 1 |
  ForEach-Object { $_.Group.Path; "" }</code></pre>"""

PAGES.append({"slug":"find-duplicate-files-external-hard-drive", "kind":"howto",
"en": {"title":"How to Find Duplicate Files on an External Hard Drive (Windows)",
 "desc":"Backup drive full of copies? Find duplicate files on an external hard drive or USB drive in Windows 10 and 11 with FileSweep's free scan, and clean them safely.",
 "h1":"How to find duplicate files on an external hard drive", "mod":"2026-12-25", "pub":"2026-12-25",
 "cta_t":"Scan your external drive for duplicates, free",
 "cta_p":"Plug it in, pick the drive and see every exact copy and the space you'd get back. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">If you've backed up the same folders more than once, your external drive is probably full of copies. <strong>FileSweep</strong> scans the whole drive for free, groups every exact copy (even ones with different names), and lets you clear them out while keeping one of each file.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Find duplicates on your external drive with FileSweep</h2>
<ol>
<li><strong>Plug in the drive</strong> and wait for it to show up in File Explorer. Note its letter, like <code>E:</code>.</li>
<li><strong>Open FileSweep, press Browse and pick the drive.</strong> You can also pick one folder on it, like <code>E:\Backups</code>.</li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside the files, not just the names. A big drive can take a few minutes.</li>
<li><strong>Check the Recoverable space number.</strong> That's how much room you'd get back by keeping one copy of each file.</li>
<li><strong>Sort by Recoverable space, review, and clean.</strong> Click any file to see why it's a copy and where the original is. Tick the copies and press <strong>Move selected to Recycle Bin</strong>.</li>
</ol>
<figure><img src="/img/guide-cdrive-scan.webp" width="1200" height="191" loading="lazy" alt="FileSweep scan results: 49,160 files scanned, 10,345 duplicate files, 4.1 GB recoverable space">
<figcaption>A real FileSweep scan on one PC: 10,345 duplicate files and 4.1 GB to get back. This one was a C: drive; an external drive works the same way, and your number will be different.</figcaption></figure>
<p>You can remove 10 files free to try it. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>

<h2>Why backup drives fill up with copies</h2>
<ul>
<li><strong>"Just in case" backups:</strong> you dragged your whole Documents folder over again instead of only what changed. Now there's <code>Documents</code>, <code>Documents (2)</code> and <code>Backup March</code>.</li>
<li><strong>Old computers:</strong> every time you replaced a laptop, its files got dumped into a new folder on the drive.</li>
<li><strong>Phone photo dumps:</strong> the same camera roll copied over every few months, with all the old photos included again.</li>
<li><strong>Renamed copies:</strong> <code>IMG_2041.jpg</code> in one folder is <code>Beach trip.jpg</code> in another. Searching by name won't catch these. FileSweep does.</li>
</ul>

<h2>Before you clean a backup drive</h2>
<ul>
<li><strong>Keep your real backup.</strong> A file that's on your PC and also on the external drive is a backup. FileSweep scans one drive at a time, so it only finds copies <em>inside</em> the drive you picked and won't touch the files on your PC.</li>
<li><strong>Know whether the drive has a Recycle Bin.</strong> External hard drives formatted as NTFS usually do. Many USB flash drives and SD cards don't, so Windows may delete files from them right away. On those, review the list carefully before you clean.</li>
<li><strong>Empty the drive's Recycle Bin</strong> when you're sure. The space comes back only after that.</li>
</ul>

<h2>Can you do it without an app?</h2>
<p>Yes, with PowerShell. Open <strong>Windows PowerShell</strong> from Start and paste this. Change <code>E:\</code> to your drive letter. It lists identical files and deletes nothing.</p>
""" + EXT_PS + r"""
<p class="muted">On a big drive this can take a long time and prints thousands of lines. It doesn't tell you which file is the original or how much space you'd save, and you delete each copy by hand.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>PowerShell</th></tr>
<tr><td>Finds copies with different names</td><td><strong>Yes</strong></td><td>Yes</td></tr>
<tr><td>Shows which file is the original</td><td><strong>Yes, and why</strong></td><td>No</td></tr>
<tr><td>Shows the space you'd get back</td><td><strong>Yes</strong></td><td>No</td></tr>
<tr><td>Removing the copies</td><td><strong>All at once, after a final check</strong></td><td>One by one, by hand</td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then $14.99 once</td><td>Free</td></tr>
</table></div>

<p>Running low on your PC too? See <a href="/c-drive-full-windows-11/">what to do when your C: drive is full</a>.</p>

<h2>Common questions</h2>
""" + faq_html(EXT_FAQ_EN),
 "faq":EXT_FAQ_EN},
"ar": {"title":"طريقة البحث عن الملفات المكررة في القرص الخارجي (ويندوز)",
 "desc":"امتلأ القرص الخارجي بالنسخ المكررة؟ ابحث عن الملفات المكررة في القرص الخارجي أو الفلاش على ويندوز 10 و11 بفحص FileSweep المجاني، واحذفها بأمان.",
 "h1":"طريقة البحث عن الملفات المكررة في القرص الخارجي", "mod":"2026-12-25", "pub":"2026-12-25",
 "cta_t":"افحص القرص الخارجي مجانًا",
 "cta_p":"وصّله، واختر القرص، وشاهد كل نسخة مطابقة والمساحة التي تستعيدها. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
 "body":r"""
<p class="lead">إن كنت نسخت المجلدات نفسها احتياطيًا أكثر من مرة، فالقرص الخارجي غالبًا مليء بالنسخ المكررة. <strong>FileSweep</strong> يفحص القرص كاملًا مجانًا، ويجمع كل نسخة مطابقة حتى لو اختلف اسمها، ويتيح لك حذفها مع الاحتفاظ بنسخة واحدة من كل ملف.</p>
<p><a class="btn" href="/?lang=ar" data-cta="1">حمّل FileSweep مجانًا</a></p>

<h2>ابحث عن المكرر في القرص الخارجي باستخدام FileSweep</h2>
<ol>
<li><strong>وصّل القرص</strong> وانتظر حتى يظهر في مستكشف الملفات. لاحظ حرفه، مثل <code dir="ltr">E:</code>.</li>
<li><strong>افتح FileSweep واضغط زر الاستعراض (Browse) واختر القرص.</strong> ويمكنك اختيار مجلد واحد فيه، مثل <code dir="ltr">E:\Backups</code>.</li>
<li><strong>ابدأ الفحص (Scan for Duplicates).</strong> يقارن FileSweep محتوى الملفات لا أسماءها فقط. القرص الكبير قد يأخذ بضع دقائق.</li>
<li><strong>انظر إلى رقم المساحة القابلة للاستعادة (Recoverable space).</strong> هذه المساحة التي ترجع لك إذا احتفظت بنسخة واحدة من كل ملف.</li>
<li><strong>رتّب حسب المساحة، وراجع، ثم نظّف.</strong> اضغط على أي ملف لتعرف لماذا هو نسخة وأين الأصل. حدّد النسخ واضغط <strong>Move selected to Recycle Bin</strong>.</li>
</ol>
<figure><img src="/img/guide-cdrive-scan.webp" width="1200" height="191" loading="lazy" alt="نتائج فحص FileSweep: فحص 49,160 ملفًا، و10,345 ملفًا مكررًا، و4.1 جيجابايت قابلة للاستعادة">
<figcaption>فحص حقيقي في FileSweep على جهاز واحد: 10,345 ملفًا مكررًا و4.1 جيجابايت يمكن استعادتها. هذا الفحص كان للقرص C، والقرص الخارجي يُفحص بالطريقة نفسها، ورقمك سيكون مختلفًا.</figcaption></figure>
<p>يمكنك حذف 10 ملفات مجانًا للتجربة. والتنظيف غير المحدود <strong>بـ14.99 دولار مرة واحدة</strong>، بدون اشتراك.</p>

<h2>لماذا يمتلئ القرص الاحتياطي بالنسخ؟</h2>
<ul>
<li><strong>نسخ «احتياطًا»:</strong> سحبت مجلد المستندات كاملًا مرة أخرى بدل ما تغيّر فقط، فصار عندك <code>Documents</code> و<code>Documents (2)</code> و«نسخة مارس».</li>
<li><strong>الأجهزة القديمة:</strong> كلما غيّرت اللابتوب، نُقلت ملفاته كلها إلى مجلد جديد على القرص.</li>
<li><strong>صور الجوال:</strong> ألبوم الكاميرا نفسه يُنقل كل بضعة أشهر ومعه كل الصور القديمة مرة أخرى.</li>
<li><strong>نسخ بأسماء مختلفة:</strong> <code>IMG_2041.jpg</code> في مجلد هي «رحلة البحر.jpg» في مجلد آخر. البحث بالاسم لا يجدها، وFileSweep يجدها.</li>
</ul>

<h2>قبل أن تنظف القرص الاحتياطي</h2>
<ul>
<li><strong>احتفظ بنسختك الاحتياطية الحقيقية.</strong> الملف الموجود على جهازك وعلى القرص الخارجي نسخة احتياطية. يفحص FileSweep قرصًا واحدًا في كل مرة، فيجد النسخ <em>داخل</em> القرص الذي اخترته فقط، ولا يلمس ملفات جهازك.</li>
<li><strong>اعرف هل للقرص سلة محذوفات.</strong> الأقراص الخارجية بتنسيق NTFS لها سلة عادةً. أما كثير من الفلاشات وبطاقات الذاكرة فليس لها سلة، فقد يحذف ويندوز الملفات منها مباشرة. راجع القائمة جيدًا قبل التنظيف فيها.</li>
<li><strong>أفرغ سلة محذوفات القرص</strong> عندما تتأكد. المساحة لا ترجع إلا بعد ذلك.</li>
</ul>

<h2>هل يمكنك فعلها بدون برنامج؟</h2>
<p>نعم، بأمر PowerShell. افتح <strong>Windows PowerShell</strong> من قائمة «ابدأ» والصق هذا الأمر، وغيّر <code dir="ltr">E:\</code> إلى حرف قرصك. يعرض الملفات المتطابقة ولا يحذف شيئًا.</p>
""" + EXT_PS + r"""
<p class="muted">في القرص الكبير قد يأخذ وقتًا طويلًا ويطبع آلاف الأسطر. لا يحدد أي ملف هو الأصل ولا كم مساحة ستوفر، وتحذف كل نسخة بنفسك.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>PowerShell</th></tr>
<tr><td>يجد النسخ ذات الأسماء المختلفة</td><td><strong>نعم</strong></td><td>نعم</td></tr>
<tr><td>يوضح أي ملف هو الأصل</td><td><strong>نعم، مع السبب</strong></td><td>لا</td></tr>
<tr><td>يعرض المساحة التي تستعيدها</td><td><strong>نعم</strong></td><td>لا</td></tr>
<tr><td>حذف النسخ</td><td><strong>دفعة واحدة بعد تحقق أخير</strong></td><td>واحدة واحدة يدويًا</td></tr>
<tr><td>التكلفة</td><td>الفحص وحذف 10 ملفات مجانًا، ثم 14.99 دولار مرة واحدة</td><td>مجاني</td></tr>
</table></div>

<p>وإن كان جهازك ممتلئًا أيضًا، شاهد <a href="/ar/c-drive-full-windows-11/">ماذا تفعل عندما يمتلئ القرص C</a>.</p>

<h2>أسئلة شائعة</h2>
""" + faq_html(EXT_FAQ_AR),
 "faq":EXT_FAQ_AR},
})

# ---------------------------------------------------------------- Duplicate music how-to (26 Dec 2026, English written first for US readers)
MUSIC_FAQ_EN = [
 ("Will FileSweep find the same song at a different quality?", "No. A 128 kbps MP3 and a 320 kbps MP3 of the same song are different files, so FileSweep keeps both. It only lists exact copies, which is why it never removes a song you'd miss."),
 ("Why are some obvious duplicates not listed?", "If one copy had its tags edited (a new album name, artist or cover art), the file changed, so it's no longer an exact copy. FileSweep plays it safe and leaves those for you to decide."),
 ("Will deleting duplicates break my playlists?", "A playlist that points to a removed copy will show that song as missing. FileSweep keeps the original by location, name and dates, so most playlists that point to the original keep working. Check your main playlists after cleaning."),
 ("Can I scan my iTunes or Apple Music folder?", "Yes. Pick the folder in FileSweep, usually Music\\iTunes\\iTunes Media. After cleaning, let iTunes or the Apple Music app find the missing items, or remove them from the library."),
 ("Is FileSweep free?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]
MUSIC_FAQ_AR = [
 ("هل يجد FileSweep الأغنية نفسها بجودة مختلفة؟", "لا. ملف MP3 بجودة 128 وآخر بجودة 320 للمقطع نفسه ملفان مختلفان، فيحتفظ FileSweep بالاثنين. هو يعرض النسخ المطابقة تمامًا فقط، ولهذا لا يحذف مقطعًا قد تحتاجه."),
 ("لماذا لا تظهر بعض النسخ الواضحة؟", "إن عُدّلت بيانات إحدى النسخ (اسم الألبوم أو الفنان أو صورة الغلاف)، فقد تغيّر الملف ولم يعد نسخة مطابقة. يترك FileSweep هذه النسخ لتقرر أنت، احتياطًا."),
 ("هل يخرب حذف المكرر قوائم التشغيل؟", "قائمة التشغيل التي تشير إلى نسخة محذوفة ستظهر المقطع مفقودًا. يحتفظ FileSweep بالأصل حسب المكان والاسم والتواريخ، فأغلب القوائم التي تشير إلى الأصل تبقى سليمة. راجع قوائمك المهمة بعد التنظيف."),
 ("هل أستطيع فحص مجلد iTunes؟", "نعم. اختر المجلد في FileSweep، وهو غالبًا Music\\iTunes\\iTunes Media. بعد التنظيف، دع iTunes أو تطبيق Apple Music يبحث عن العناصر المفقودة أو احذفها من المكتبة."),
 ("هل FileSweep مجاني؟", "الفحص مجاني بلا حد زمني، ويمكنك حذف 10 ملفات مجانًا. التنظيف غير المحدود بدفعة واحدة: 14.99 دولار لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا. بدون اشتراك."),
]
MUSIC_PS = r"""<pre><code>Get-ChildItem ([Environment]::GetFolderPath('MyMusic')) -Recurse -File -Include *.mp3,*.m4a,*.flac,*.wav,*.wma |
  Group-Object Length | Where-Object Count -gt 1 | ForEach-Object { $_.Group } |
  Get-FileHash | Group-Object Hash | Where-Object Count -gt 1 |
  ForEach-Object { $_.Group.Path; "" }</code></pre>"""

PAGES.append({"slug":"delete-duplicate-music-files-windows", "kind":"howto",
"en": {"title":"How to Delete Duplicate Music Files in Windows 10 and 11",
 "desc":"Same songs showing up two or three times? Find and delete duplicate music files (MP3, M4A, FLAC) in Windows with FileSweep's free scan, without losing a track.",
 "h1":"How to delete duplicate music files in Windows", "mod":"2026-12-26", "pub":"2026-12-26",
 "cta_t":"Find the duplicate songs in your library, free",
 "cta_p":"Scan your Music folder and see every exact copy and the space it takes. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">If the same songs show up two or three times in your library, you've got exact copies eating space. <strong>FileSweep</strong> scans your Music folder for free, finds every exact copy (even when the file names don't match), and clears them out while keeping one of each track.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Delete duplicate songs with FileSweep</h2>
<ol>
<li><strong>Open FileSweep and press Browse.</strong> Pick your <strong>Music</strong> folder. If you use iTunes, pick <code>Music\iTunes\iTunes Media</code>. Music on an external drive works too.</li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside the files, so <code>01 Track.mp3</code> and <code>Song Title (1).mp3</code> still match if they're the same file.</li>
<li><strong>Narrow it to music.</strong> Type <code>.mp3</code> (or <code>.m4a</code>, <code>.flac</code>) in the <strong>Search</strong> box to see just your songs.</li>
<li><strong>Click a song to see why it's a copy.</strong> FileSweep tells you if it's safe to remove and which copy it keeps as the original.</li>
<li><strong>Tick the copies and press Move selected to Recycle Bin.</strong> FileSweep checks each file one more time first.</li>
</ol>
<p>You can remove 10 files free to try it. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>

<h2>What counts as a duplicate song?</h2>
<p>FileSweep only lists <strong>exact copies</strong>. That's what keeps your library safe.</p>
<div class="tw"><table class="slim">
<tr><th>In your library</th><th>Does FileSweep list it?</th></tr>
<tr><td>The same file in two folders</td><td><strong>Yes</strong></td></tr>
<tr><td>The same file under another name, like <code>Track 03.mp3</code> and <code>Song (1).mp3</code></td><td><strong>Yes</strong></td></tr>
<tr><td>An album you imported or downloaded twice</td><td><strong>Yes</strong>, when the files are identical</td></tr>
<tr><td>The same song at a different quality (128 vs 320 kbps)</td><td>No, those are different files</td></tr>
<tr><td>A copy whose tags or cover art were edited</td><td>No, editing tags changes the file</td></tr>
<tr><td>A live version, remaster or radio edit</td><td>No, those are different recordings</td></tr>
</table></div>

<h2>Where duplicate music comes from</h2>
<ul>
<li><strong>Importing the same CD or album twice</strong>, often years apart.</li>
<li><strong>Copying your library to a new PC</strong> on top of an old copy that was already there.</li>
<li><strong>iTunes "Copy files to iTunes Media folder"</strong> making a second copy of songs you added from another folder.</li>
<li><strong>Downloads saved twice</strong>, which Windows renames to <code>song (1).mp3</code>.</li>
</ul>

<h2>Before you clean your music</h2>
<ul>
<li><strong>Check your main playlists afterward.</strong> A playlist that pointed to a removed copy will show that song as missing.</li>
<li><strong>Keep your backup.</strong> Music on an external drive that matches your PC is a backup. Scan each drive on its own.</li>
<li><strong>Empty the Recycle Bin</strong> once you've played a few albums and everything's there.</li>
</ul>

<h2>Can you do it without an app?</h2>
<p>Yes, with PowerShell. Open <strong>Windows PowerShell</strong> from Start and paste this. It lists identical songs in your Music folder and deletes nothing.</p>
""" + MUSIC_PS + r"""
<p class="muted">Each block of lines is one song and its copies. It doesn't say which is the original, and you delete each copy by hand.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>PowerShell</th></tr>
<tr><td>Finds copies with different names</td><td><strong>Yes</strong></td><td>Yes</td></tr>
<tr><td>Shows which copy is the original</td><td><strong>Yes, and why</strong></td><td>No</td></tr>
<tr><td>Shows the space you'd get back</td><td><strong>Yes</strong></td><td>No</td></tr>
<tr><td>Removing the copies</td><td><strong>All at once, to the Recycle Bin</strong></td><td>One by one, by hand</td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then $14.99 once</td><td>Free</td></tr>
</table></div>

<p>Photos piling up too? See <a href="/delete-duplicate-photos-windows-11/">how to delete duplicate photos in Windows 11</a>.</p>

<h2>Common questions</h2>
""" + faq_html(MUSIC_FAQ_EN),
 "faq":MUSIC_FAQ_EN},
"ar": {"title":"طريقة حذف الأغاني والملفات الصوتية المكررة في ويندوز 10 و11",
 "desc":"نفس المقاطع تظهر مرتين أو ثلاثًا؟ ابحث عن الملفات الصوتية المكررة (MP3 وM4A وFLAC) واحذفها في ويندوز بفحص FileSweep المجاني، دون أن تفقد أي مقطع.",
 "h1":"طريقة حذف الملفات الصوتية المكررة في ويندوز", "mod":"2026-12-26", "pub":"2026-12-26",
 "cta_t":"اعرف المقاطع المكررة في مكتبتك، مجانًا",
 "cta_p":"افحص مجلد الموسيقى وشاهد كل نسخة مطابقة والمساحة التي تأخذها. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
 "body":r"""
<p class="lead">إن كانت المقاطع نفسها تظهر مرتين أو ثلاثًا في مكتبتك، فعندك نسخ مطابقة تأكل المساحة. <strong>FileSweep</strong> يفحص مجلد الموسيقى مجانًا، ويجد كل نسخة مطابقة حتى لو اختلفت الأسماء، ويحذفها مع الاحتفاظ بنسخة واحدة من كل مقطع.</p>
<p><a class="btn" href="/?lang=ar" data-cta="1">حمّل FileSweep مجانًا</a></p>

<h2>احذف المقاطع المكررة باستخدام FileSweep</h2>
<ol>
<li><strong>افتح FileSweep واضغط زر الاستعراض (Browse).</strong> اختر مجلد <strong>الموسيقى</strong>. وإن كنت تستخدم iTunes فاختر <code dir="ltr">Music\iTunes\iTunes Media</code>. والموسيقى على قرص خارجي تُفحص أيضًا.</li>
<li><strong>ابدأ الفحص (Scan for Duplicates).</strong> يقارن FileSweep محتوى الملفات، فيتطابق <code>01 Track.mp3</code> و<code>Song Title (1).mp3</code> ما داما الملف نفسه.</li>
<li><strong>اعرض الملفات الصوتية فقط.</strong> اكتب <code>.mp3</code> (أو <code>.m4a</code> أو <code>.flac</code>) في خانة البحث (Search).</li>
<li><strong>اضغط على أي مقطع لتعرف لماذا هو نسخة.</strong> يخبرك FileSweep هل حذفه آمن وأي نسخة يحتفظ بها كأصل.</li>
<li><strong>حدّد النسخ واضغط Move selected to Recycle Bin.</strong> يتحقق FileSweep من كل ملف مرة أخيرة قبل النقل.</li>
</ol>
<p>يمكنك حذف 10 ملفات مجانًا للتجربة. والتنظيف غير المحدود <strong>بـ14.99 دولار مرة واحدة</strong>، بدون اشتراك.</p>

<h2>ما الذي يُعد مقطعًا مكررًا؟</h2>
<p>يعرض FileSweep <strong>النسخ المطابقة تمامًا</strong> فقط، وهذا ما يحفظ مكتبتك.</p>
<div class="tw"><table class="slim">
<tr><th>في مكتبتك</th><th>هل يعرضه FileSweep؟</th></tr>
<tr><td>الملف نفسه في مجلدين</td><td><strong>نعم</strong></td></tr>
<tr><td>الملف نفسه باسم آخر، مثل <code>Track 03.mp3</code> و<code>Song (1).mp3</code></td><td><strong>نعم</strong></td></tr>
<tr><td>ألبوم نقلته أو نزّلته مرتين</td><td><strong>نعم</strong>، ما دامت الملفات متطابقة</td></tr>
<tr><td>المقطع نفسه بجودة مختلفة (128 مقابل 320)</td><td>لا، هما ملفان مختلفان</td></tr>
<tr><td>نسخة عُدّلت بياناتها أو صورة غلافها</td><td>لا، تعديل البيانات يغيّر الملف</td></tr>
<tr><td>تسجيل مباشر أو نسخة معاد إنتاجها</td><td>لا، تسجيلان مختلفان</td></tr>
</table></div>

<h2>من أين تأتي المقاطع المكررة؟</h2>
<ul>
<li><strong>نقل الألبوم نفسه مرتين</strong>، وغالبًا بفارق سنوات.</li>
<li><strong>نسخ المكتبة إلى جهاز جديد</strong> فوق نسخة قديمة كانت موجودة.</li>
<li><strong>خيار iTunes «نسخ الملفات إلى مجلد iTunes Media»</strong> الذي يصنع نسخة ثانية من مقاطع أضفتها من مجلد آخر.</li>
<li><strong>تنزيلات محفوظة مرتين</strong>، فيسميها ويندوز <code>song (1).mp3</code>.</li>
</ul>

<h2>قبل أن تنظف مكتبتك</h2>
<ul>
<li><strong>راجع قوائم التشغيل المهمة بعد التنظيف.</strong> القائمة التي كانت تشير إلى نسخة محذوفة ستظهر المقطع مفقودًا.</li>
<li><strong>احتفظ بنسختك الاحتياطية.</strong> الموسيقى على قرص خارجي تطابق جهازك هي نسخة احتياطية. افحص كل قرص وحده.</li>
<li><strong>أفرغ سلة المحذوفات</strong> بعد أن تشغّل بعض الألبومات وتتأكد أن كل شيء موجود.</li>
</ul>

<h2>هل يمكنك فعلها بدون برنامج؟</h2>
<p>نعم، بأمر PowerShell. افتح <strong>Windows PowerShell</strong> من قائمة «ابدأ» والصق هذا الأمر. يعرض المقاطع المتطابقة في مجلد الموسيقى ولا يحذف شيئًا.</p>
""" + MUSIC_PS + r"""
<p class="muted">كل مجموعة أسطر هي مقطع واحد ونسخه. لا يحدد الأمر أيها الأصل، وتحذف كل نسخة بنفسك.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>PowerShell</th></tr>
<tr><td>يجد النسخ ذات الأسماء المختلفة</td><td><strong>نعم</strong></td><td>نعم</td></tr>
<tr><td>يوضح أي نسخة هي الأصل</td><td><strong>نعم، مع السبب</strong></td><td>لا</td></tr>
<tr><td>يعرض المساحة التي تستعيدها</td><td><strong>نعم</strong></td><td>لا</td></tr>
<tr><td>حذف النسخ</td><td><strong>دفعة واحدة إلى سلة المحذوفات</strong></td><td>واحدة واحدة يدويًا</td></tr>
<tr><td>التكلفة</td><td>الفحص وحذف 10 ملفات مجانًا، ثم 14.99 دولار مرة واحدة</td><td>مجاني</td></tr>
</table></div>

<p>والصور أيضًا؟ شاهد <a href="/ar/delete-duplicate-photos-windows-11/">طريقة حذف الصور المكررة في ويندوز 11</a>.</p>

<h2>أسئلة شائعة</h2>
""" + faq_html(MUSIC_FAQ_AR),
 "faq":MUSIC_FAQ_AR},
})

# ---------------------------------------------------------------- Duplicate videos how-to (28 Dec 2026, English written first for US readers)
VID_FAQ_EN = [
 ("Why start with videos?", "Videos are the biggest files most people have. One duplicate phone video can take as much space as a few hundred photos, so removing a handful of copies often frees more space than cleaning thousands of small files."),
 ("Will FileSweep find a video I trimmed or exported again?", "No. A trimmed clip, a re-export or a compressed version is a different file, so FileSweep keeps both. It only lists exact copies, so it never removes the version you edited."),
 ("Does it work with videos from my iPhone?", "Yes. Once your iPhone videos (.mov or .mp4) are on your PC, FileSweep compares them like any other file. Videos imported twice are a very common source of duplicates."),
 ("What if I delete the wrong video?", "FileSweep moves copies to the Recycle Bin and never deletes them for good. Open the Recycle Bin, right-click the video and choose Restore."),
 ("Is FileSweep free?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]
VID_FAQ_AR = [
 ("لماذا أبدأ بالفيديو؟", "الفيديو أكبر الملفات عند أغلب الناس. فيديو جوال مكرر واحد قد يأخذ مساحة مئات الصور، لذلك حذف بضع نسخ كثيرًا ما يوفر مساحة أكثر من تنظيف آلاف الملفات الصغيرة."),
 ("هل يجد FileSweep فيديو قصصته أو صدّرته مرة أخرى؟", "لا. المقطع المقصوص أو المعاد تصديره أو المضغوط ملف مختلف، فيحتفظ FileSweep بالاثنين. هو يعرض النسخ المطابقة تمامًا فقط، فلا يحذف النسخة التي عدّلتها."),
 ("هل يعمل مع فيديوهات الآيفون؟", "نعم. بعد نقل فيديوهات الآيفون (.mov أو .mp4) إلى الكمبيوتر، يقارنها FileSweep مثل أي ملف آخر. والفيديوهات المنقولة مرتين من أكثر أسباب التكرار."),
 ("ماذا لو حذفت فيديو بالخطأ؟", "FileSweep ينقل النسخ إلى سلة المحذوفات ولا يحذفها نهائيًا. افتح سلة المحذوفات، واضغط على الفيديو بالزر الأيمن، ثم اختر «استعادة»."),
 ("هل FileSweep مجاني؟", "الفحص مجاني بلا حد زمني، ويمكنك حذف 10 ملفات مجانًا. التنظيف غير المحدود بدفعة واحدة: 14.99 دولار لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا. بدون اشتراك."),
]

PAGES.append({"slug":"delete-duplicate-videos-windows", "kind":"howto",
"en": {"title":"How to Find and Delete Duplicate Videos in Windows 10 and 11",
 "desc":"Duplicate videos are the biggest space hogs on most PCs. Find exact copies of your videos in Windows with FileSweep's free scan and delete them safely.",
 "h1":"How to find and delete duplicate videos in Windows", "mod":"2026-12-28", "pub":"2026-12-28",
 "cta_t":"See how much space your duplicate videos take, free",
 "cta_p":"Scan your Videos folder or the whole drive and see every exact copy, biggest first. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">Videos are usually the biggest files on your PC, so duplicate videos are the fastest way to lose space. <strong>FileSweep</strong> scans your Videos folder or your whole drive for free, puts the copies that waste the most space at the top, and removes them while keeping the original.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Delete duplicate videos with FileSweep</h2>
<ol>
<li><strong>Open FileSweep and press Browse.</strong> Pick your <strong>Videos</strong> folder. Phone videos often land in <strong>Pictures</strong> too, so if you're not sure, pick the whole drive.</li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside each file, so it finds copies even when the names are different.</li>
<li><strong>Sort by Recoverable space.</strong> Big video copies jump to the top, which is where most of your space is. Type <code>.mp4</code> or <code>.mov</code> in the <strong>Search</strong> box to see videos only.</li>
<li><strong>Click a video to see why it's a copy.</strong> FileSweep tells you if it's safe to remove and which copy it keeps as the original.</li>
<li><strong>Tick the copies and press Move selected to Recycle Bin.</strong> FileSweep checks each file one more time first. Empty the Recycle Bin to get the space back.</li>
</ol>
<p>You can remove 10 files free to try it, and with videos those 10 files can be gigabytes. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>

<h2>What counts as a duplicate video?</h2>
<div class="tw"><table class="slim">
<tr><th>On your PC</th><th>Does FileSweep list it?</th></tr>
<tr><td>The same video in two folders</td><td><strong>Yes</strong></td></tr>
<tr><td>The same video under another name, like <code>IMG_4120.MOV</code> and <code>Birthday.MOV</code></td><td><strong>Yes</strong></td></tr>
<tr><td>Phone videos imported to the PC twice</td><td><strong>Yes</strong>, when the files are identical</td></tr>
<tr><td>A video you downloaded twice, like <code>clip (1).mp4</code></td><td><strong>Yes</strong></td></tr>
<tr><td>A trimmed, re-exported or compressed version</td><td>No, those are different files</td></tr>
<tr><td>The copy a chat app made when you shared it</td><td>No, the app re-encoded it</td></tr>
</table></div>

<h2>Where duplicate videos come from</h2>
<ul>
<li><strong>Phone imports:</strong> the Photos app or a cable import copies the whole camera roll again, old videos included.</li>
<li><strong>Cloud downloads:</strong> you downloaded your Google Photos or iCloud videos to the PC, and some were already there.</li>
<li><strong>Old PC transfers:</strong> the Videos folder from your last computer was copied over "just in case".</li>
<li><strong>Project folders:</strong> raw clips copied into each editing project instead of linked.</li>
</ul>

<h2>Before you delete any video</h2>
<ul>
<li><strong>Check if the folder syncs with OneDrive.</strong> Deleting a synced video on your PC also removes it from OneDrive and your other devices.</li>
<li><strong>Keep your backup.</strong> Videos on an external drive that match your PC are a backup. Scan each drive on its own. See <a href="/find-duplicate-files-external-hard-drive/">duplicates on an external hard drive</a>.</li>
<li><strong>Play the video you keep</strong> before you empty the Recycle Bin.</li>
</ul>

<h2>Can you do it by hand?</h2>
<p>For a few videos, yes. In File Explorer, open your Videos folder, choose <strong>View</strong>, then <strong>Details</strong>, and click the <strong>Size</strong> column. Videos with the exact same size are worth checking. Play them, then delete the extra one.</p>
<p class="muted">This only works for a small folder, misses copies in other folders, and you have to compare every pair yourself.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>File Explorer</th></tr>
<tr><td>Finds copies in every folder</td><td><strong>Yes</strong></td><td>One folder at a time</td></tr>
<tr><td>Confirms the content is identical</td><td><strong>Yes</strong></td><td>No, you compare by eye</td></tr>
<tr><td>Shows the space you'd get back</td><td><strong>Yes, biggest first</strong></td><td>No</td></tr>
<tr><td>Removing the copies</td><td><strong>All at once, to the Recycle Bin</strong></td><td>By hand</td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then $14.99 once</td><td>Free</td></tr>
</table></div>

<p>Running out of space on C:? See <a href="/c-drive-full-windows-11/">what to do when your C: drive is full</a>.</p>

<h2>Common questions</h2>
""" + faq_html(VID_FAQ_EN),
 "faq":VID_FAQ_EN},
"ar": {"title":"طريقة البحث عن الفيديوهات المكررة وحذفها في ويندوز 10 و11",
 "desc":"الفيديوهات المكررة أكبر ما يأكل مساحة الكمبيوتر. ابحث عن النسخ المطابقة من فيديوهاتك في ويندوز بفحص FileSweep المجاني واحذفها بأمان.",
 "h1":"طريقة البحث عن الفيديوهات المكررة وحذفها في ويندوز", "mod":"2026-12-28", "pub":"2026-12-28",
 "cta_t":"اعرف كم تأخذ الفيديوهات المكررة من مساحتك، مجانًا",
 "cta_p":"افحص مجلد الفيديو أو القرص كاملًا وشاهد كل نسخة مطابقة، الأكبر أولًا. بدون حساب وبدون بطاقة. لويندوز 10 و11.",
 "body":r"""
<p class="lead">الفيديو غالبًا أكبر الملفات على جهازك، لذلك الفيديوهات المكررة أسرع طريقة لضياع المساحة. <strong>FileSweep</strong> يفحص مجلد الفيديو أو القرص كاملًا مجانًا، ويضع النسخ التي تهدر أكبر مساحة في الأعلى، ويحذفها مع الاحتفاظ بالأصل.</p>
<p><a class="btn" href="/?lang=ar" data-cta="1">حمّل FileSweep مجانًا</a></p>

<h2>احذف الفيديوهات المكررة باستخدام FileSweep</h2>
<ol>
<li><strong>افتح FileSweep واضغط زر الاستعراض (Browse).</strong> اختر مجلد <strong>الفيديو</strong>. وفيديوهات الجوال تُحفظ كثيرًا في مجلد <strong>الصور</strong> أيضًا، فإن لم تكن متأكدًا فاختر القرص كاملًا.</li>
<li><strong>ابدأ الفحص (Scan for Duplicates).</strong> يقارن FileSweep محتوى كل ملف، فيجد النسخ حتى لو اختلفت الأسماء.</li>
<li><strong>رتّب حسب المساحة القابلة للاستعادة (Recoverable space).</strong> نسخ الفيديو الكبيرة تصعد للأعلى، وهناك أغلب مساحتك. واكتب <code>.mp4</code> أو <code>.mov</code> في خانة البحث (Search) لترى الفيديو فقط.</li>
<li><strong>اضغط على أي فيديو لتعرف لماذا هو نسخة.</strong> يخبرك FileSweep هل حذفه آمن وأي نسخة يحتفظ بها كأصل.</li>
<li><strong>حدّد النسخ واضغط Move selected to Recycle Bin.</strong> يتحقق FileSweep من كل ملف مرة أخيرة. ثم أفرغ سلة المحذوفات لتستعيد المساحة.</li>
</ol>
<p>يمكنك حذف 10 ملفات مجانًا للتجربة، ومع الفيديو قد تكون هذه الملفات العشرة جيجابايتات. والتنظيف غير المحدود <strong>بـ14.99 دولار مرة واحدة</strong>، بدون اشتراك.</p>

<h2>ما الذي يُعد فيديو مكررًا؟</h2>
<div class="tw"><table class="slim">
<tr><th>على جهازك</th><th>هل يعرضه FileSweep؟</th></tr>
<tr><td>الفيديو نفسه في مجلدين</td><td><strong>نعم</strong></td></tr>
<tr><td>الفيديو نفسه باسم آخر، مثل <code>IMG_4120.MOV</code> و<code>Birthday.MOV</code></td><td><strong>نعم</strong></td></tr>
<tr><td>فيديوهات الجوال المنقولة إلى الكمبيوتر مرتين</td><td><strong>نعم</strong>، ما دامت الملفات متطابقة</td></tr>
<tr><td>فيديو نزّلته مرتين، مثل <code>clip (1).mp4</code></td><td><strong>نعم</strong></td></tr>
<tr><td>نسخة مقصوصة أو معاد تصديرها أو مضغوطة</td><td>لا، هي ملفات مختلفة</td></tr>
<tr><td>النسخة التي صنعها تطبيق المحادثة عند الإرسال</td><td>لا، التطبيق أعاد ترميزها</td></tr>
</table></div>

<h2>من أين تأتي الفيديوهات المكررة؟</h2>
<ul>
<li><strong>نقل الجوال:</strong> تطبيق الصور أو النقل بالكابل ينسخ ألبوم الكاميرا كاملًا مرة أخرى ومعه الفيديوهات القديمة.</li>
<li><strong>التنزيل من السحابة:</strong> نزّلت فيديوهات Google Photos أو iCloud إلى الكمبيوتر وبعضها كان موجودًا.</li>
<li><strong>نقل الجهاز القديم:</strong> نُسخ مجلد الفيديو من جهازك السابق «احتياطًا».</li>
<li><strong>مجلدات المونتاج:</strong> المقاطع الخام تُنسخ في كل مشروع بدل ربطها.</li>
</ul>

<h2>قبل أن تحذف أي فيديو</h2>
<ul>
<li><strong>تأكد هل المجلد متزامن مع OneDrive.</strong> حذف فيديو متزامن من الكمبيوتر يحذفه أيضًا من OneDrive ومن أجهزتك الأخرى.</li>
<li><strong>احتفظ بنسختك الاحتياطية.</strong> الفيديوهات على قرص خارجي تطابق جهازك هي نسخة احتياطية. افحص كل قرص وحده. شاهد <a href="/ar/find-duplicate-files-external-hard-drive/">المكرر في القرص الخارجي</a>.</li>
<li><strong>شغّل الفيديو الذي تحتفظ به</strong> قبل أن تفرغ سلة المحذوفات.</li>
</ul>

<h2>هل يمكنك فعلها يدويًا؟</h2>
<p>لبضعة فيديوهات، نعم. افتح مجلد الفيديو في مستكشف الملفات، ومن قائمة <strong>عرض</strong> اختر <strong>التفاصيل</strong>، ثم اضغط على عمود <strong>الحجم</strong>. الفيديوهات التي لها الحجم نفسه تمامًا تستحق المراجعة. شغّلها ثم احذف الزائد.</p>
<p class="muted">هذه الطريقة تصلح لمجلد صغير فقط، ولا تجد النسخ في مجلدات أخرى، وعليك مقارنة كل اثنين بنفسك.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>مستكشف الملفات</th></tr>
<tr><td>يجد النسخ في كل المجلدات</td><td><strong>نعم</strong></td><td>مجلد واحد كل مرة</td></tr>
<tr><td>يتأكد أن المحتوى متطابق</td><td><strong>نعم</strong></td><td>لا، تقارن بعينك</td></tr>
<tr><td>يعرض المساحة التي تستعيدها</td><td><strong>نعم، الأكبر أولًا</strong></td><td>لا</td></tr>
<tr><td>حذف النسخ</td><td><strong>دفعة واحدة إلى سلة المحذوفات</strong></td><td>يدويًا</td></tr>
<tr><td>التكلفة</td><td>الفحص وحذف 10 ملفات مجانًا، ثم 14.99 دولار مرة واحدة</td><td>مجاني</td></tr>
</table></div>

<p>والقرص C ممتلئ؟ شاهد <a href="/ar/c-drive-full-windows-11/">ماذا تفعل عندما يمتلئ القرص C</a>.</p>

<h2>أسئلة شائعة</h2>
""" + faq_html(VID_FAQ_AR),
 "faq":VID_FAQ_AR},
})

# ---------------------------------------------------------------- Downloads folder how-to (29 Dec 2026, English only)
DL_FAQ_EN = [
 ("Is it safe to delete everything in my Downloads folder?", "Not always. People save tax forms, receipts and photos there and forget. Clear the copies and the installers you've already used first. Then look through what's left before you delete it."),
 ("Why do I have files like report (1).pdf and report (2).pdf?", "Your browser adds a number when you download a file that's already there. Most of the time they're identical copies. FileSweep confirms which ones really are the same before you remove anything."),
 ("Can Windows clean my Downloads folder automatically?", "Yes. Storage Sense can delete files in Downloads you haven't opened in a set number of days. It deletes by age, not by whether a file is a copy, so only turn it on if you never keep anything important there."),
 ("Can I delete old installers (.exe and .msi files)?", "Usually, yes. Once a program is installed, the installer isn't needed to run it. Keep the ones for software you can't download again, such as an old licensed version."),
 ("How much does FileSweep cost?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]

PAGES.append({"slug":"clean-up-downloads-folder-windows", "kind":"howto",
"en": {"title":"How to Clean Up Your Downloads Folder in Windows 10 and 11",
 "desc":"Downloads folder out of control? Remove duplicate downloads with FileSweep's free scan, clear old installers, and keep the files you actually need.",
 "h1":"How to clean up your Downloads folder in Windows", "mod":"2026-12-29", "pub":"2026-12-29",
 "cta_t":"See how many copies are hiding in Downloads, free",
 "cta_p":"Scan your Downloads folder and see every exact copy and the space it takes. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">Your Downloads folder is where copies pile up first: the same PDF saved three times, installers you grabbed twice, photos you downloaded again because you couldn't find them. <strong>FileSweep</strong> finds every exact copy in Downloads for free and clears them out, keeping one of each.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Step 1: Remove duplicate downloads with FileSweep</h2>
<ol>
<li><strong>Open FileSweep, press Browse and pick your Downloads folder.</strong></li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside the files, so <code>invoice.pdf</code> and <code>invoice (1).pdf</code> match only if they really are the same file.</li>
<li><strong>Sort by Recoverable space.</strong> Big installers and videos come first, which is where most of the space goes.</li>
<li><strong>Click any file to see why it's a copy</strong> and which one FileSweep keeps as the original.</li>
<li><strong>Press Select all duplicates, then Move selected to Recycle Bin.</strong> FileSweep checks each file one more time first.</li>
</ol>
<p>You can remove 10 files free to try it. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>
<p>Your Downloads folder probably isn't the only place with copies. Scan the whole drive once you're done here, or see <a href="/c-drive-full-windows-11/">what to do when your C: drive is full</a>.</p>

<h2>Step 2: Clear out installers you've already used</h2>
<ol>
<li>In File Explorer, open <strong>Downloads</strong> and type <code>*.exe</code> in the search box. Then try <code>*.msi</code>.</li>
<li>If the program is already installed and you can download it again from the maker's website, delete the installer.</li>
<li>Keep installers for software you can't get again, like an older licensed version.</li>
</ol>

<h2>Step 3: Sort what's left</h2>
<ul>
<li><strong>Sort by Date modified</strong> and start with the oldest files. Anything from two years ago that you haven't missed probably isn't needed.</li>
<li><strong>Move keepers out of Downloads.</strong> Tax forms go to Documents, photos to Pictures. Downloads works best as a temporary folder.</li>
<li><strong>Empty the Recycle Bin</strong> when you're sure. The space comes back only after that.</li>
</ul>

<h2>Should you let Windows clean Downloads automatically?</h2>
<p>Windows 11 can do it. Go to <strong>Settings</strong>, <strong>System</strong>, <strong>Storage</strong>, <strong>Storage Sense</strong>, and set <strong>Delete files in my Downloads folder if they haven't been opened for more than</strong> a number of days.</p>
<p class="muted">Storage Sense deletes by age, not by whether a file is a copy, and it doesn't ask first. If you ever save something important in Downloads, leave this off and clean with FileSweep instead.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>Storage Sense</th><th>By hand</th></tr>
<tr><td>Removes only true copies</td><td><strong>Yes</strong></td><td>No, deletes old files</td><td>If you check each one</td></tr>
<tr><td>Keeps one of every file</td><td><strong>Yes, and says why</strong></td><td>No</td><td>Up to you</td></tr>
<tr><td>Shows the space you'd get back first</td><td><strong>Yes</strong></td><td>No</td><td>No</td></tr>
<tr><td>Undo</td><td><strong>Recycle Bin</strong></td><td>Recycle Bin, if it's not emptied</td><td>Recycle Bin</td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then $14.99 once</td><td>Free</td><td>Free</td></tr>
</table></div>

<h2>Common questions</h2>
""" + faq_html(DL_FAQ_EN),
 "faq":DL_FAQ_EN},
})

# ---------------------------------------------------------------- Duplicate documents how-to (30 Dec 2026, English only)
DOC_FAQ_EN = [
 ("Will FileSweep find two versions of the same report?", "No. If you edited a document and saved it again, it's a different file, so FileSweep keeps both. It only lists exact copies, so it never removes a version with changes you made."),
 ("Is report.pdf the same as report (1).pdf?", "Often, but not always. Your browser adds the number when you download a file with a name that's already taken. FileSweep checks the content, so it only lists the pair if the files are really identical."),
 ("Does it look inside ZIP files or email attachments?", "No. FileSweep compares files on your drive. Attachments still inside Outlook or files inside a ZIP aren't scanned until you save or extract them."),
 ("Can I use it on a work PC?", "Yes, on files you're allowed to manage. It runs on your PC and doesn't upload file names or results anywhere. Leave shared network folders to whoever manages them."),
 ("How much does FileSweep cost?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]

PAGES.append({"slug":"find-duplicate-documents-pdf-windows", "kind":"howto",
"en": {"title":"How to Find Duplicate Documents and PDFs in Windows 10 and 11",
 "desc":"Same PDF or Word file saved in five folders? Find exact duplicate documents in Windows with FileSweep's free scan, and clean them up without losing a version you edited.",
 "h1":"How to find duplicate documents and PDFs in Windows", "mod":"2026-12-30", "pub":"2026-12-30",
 "cta_t":"Find the duplicate documents on your PC, free",
 "cta_p":"Scan your Documents folder or the whole drive and see every exact copy of your PDFs, Word and Excel files. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">Documents pile up in copies: the same PDF in Downloads, on the Desktop and in a project folder, a contract emailed to you three times, a spreadsheet saved as "final" and "final (2)". <strong>FileSweep</strong> finds every exact copy for free, tells you which one is the original, and clears the rest. Versions you actually edited stay put.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Find duplicate documents with FileSweep</h2>
<ol>
<li><strong>Open FileSweep and press Browse.</strong> Pick <strong>Documents</strong>, or the whole drive if your files live on the Desktop and in Downloads too.</li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside each file, so <code>Lease.pdf</code> and <code>Scan_0042.pdf</code> match if they're the same file.</li>
<li><strong>Narrow it to documents.</strong> Type <code>.pdf</code>, <code>.docx</code> or <code>.xlsx</code> in the <strong>Search</strong> box.</li>
<li><strong>Click a file to see why it's a copy.</strong> FileSweep shows which copy it keeps as the original, based on location, name and dates.</li>
<li><strong>Tick the copies and press Move selected to Recycle Bin.</strong> FileSweep checks each file one more time first.</li>
</ol>
<p>You can remove 10 files free to try it. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>

<h2>What counts as a duplicate document?</h2>
<div class="tw"><table class="slim">
<tr><th>On your PC</th><th>Does FileSweep list it?</th></tr>
<tr><td>The same PDF in Downloads and on the Desktop</td><td><strong>Yes</strong></td></tr>
<tr><td>The same file under another name, like <code>Invoice-1042.pdf</code> and <code>Invoice (1).pdf</code></td><td><strong>Yes</strong>, when the content is identical</td></tr>
<tr><td>An attachment you saved from several emails</td><td><strong>Yes</strong></td></tr>
<tr><td>A Word file you edited and saved as a new version</td><td>No, it's a different file</td></tr>
<tr><td>A Word file and the PDF you exported from it</td><td>No, they're different file types</td></tr>
<tr><td>Two scans of the same paper</td><td>No, every scan is a new file</td></tr>
</table></div>

<h2>Where duplicate documents come from</h2>
<ul>
<li><strong>Email attachments</strong> saved again every time someone replies with the same file.</li>
<li><strong>Downloads</strong> of the same bank statement or form, which your browser renames with (1), (2) and so on.</li>
<li><strong>"Just in case" copies</strong> to the Desktop or a USB drive before a trip or a new laptop.</li>
<li><strong>Project folders</strong> where the same reference PDFs get copied into each one.</li>
</ul>

<h2>Before you delete any document</h2>
<ul>
<li><strong>Check whether the folder syncs with OneDrive, Dropbox or Google Drive.</strong> Deleting a synced file on your PC usually removes it from the cloud and your other devices too.</li>
<li><strong>Keep records you're required to keep,</strong> like tax returns and contracts. One copy is enough; FileSweep always leaves one.</li>
<li><strong>Empty the Recycle Bin</strong> only once you've opened the copies you kept.</li>
</ul>

<h2>Can you do it by hand?</h2>
<p>For a few files, yes. In File Explorer, search for <code>(1)</code> or <code>- Copy</code>, switch to <strong>View</strong>, <strong>Details</strong>, and sort by <strong>Size</strong>. Open files with the same size and compare them yourself.</p>
<p class="muted">This misses copies with different names and copies in other folders, and you have to open every pair.</p>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>File Explorer</th></tr>
<tr><td>Finds copies with different names</td><td><strong>Yes</strong></td><td>No</td></tr>
<tr><td>Confirms the content is identical</td><td><strong>Yes</strong></td><td>No, you compare by eye</td></tr>
<tr><td>Shows which copy is the original</td><td><strong>Yes, and why</strong></td><td>No</td></tr>
<tr><td>Removing the copies</td><td><strong>All at once, to the Recycle Bin</strong></td><td>By hand</td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then $14.99 once</td><td>Free</td></tr>
</table></div>

<p>Downloads folder a mess too? See <a href="/clean-up-downloads-folder-windows/">how to clean up your Downloads folder</a>.</p>

<h2>Common questions</h2>
""" + faq_html(DOC_FAQ_EN),
 "faq":DOC_FAQ_EN},
})

# ---------------------------------------------------------------- Laptop storage full how-to (31 Dec 2026, English only)
LAP_FAQ_EN = [
 ("Why does my 256 GB laptop fill up so fast?", "Windows and its updates take a big share before you save anything, and the rest goes fast with photos, videos and downloads, often saved more than once. A laptop with a small SSD has no room for copies."),
 ("Can I add more storage to my laptop instead?", "Sometimes. Some laptops let you swap the SSD, others don't. An external drive or cloud storage helps for files you rarely open. Either way, removing copies first means you're not paying to store the same file twice."),
 ("Is it safe to delete duplicates on a laptop SSD?", "Yes, when only the copies go and one of each file stays. FileSweep keeps the original, checks each file again before cleaning, and moves copies to the Recycle Bin so you can undo."),
 ("Will cleaning up make my laptop faster?", "It can help if the drive is almost full, since Windows needs free space to work well. Freeing space won't make a slow processor faster, but a nearly full SSD often feels sluggish."),
 ("How much does FileSweep cost?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]

PAGES.append({"slug":"laptop-storage-full-windows", "kind":"howto",
"en": {"title":"Laptop Storage Full? How to Free Up Space on Windows 10 and 11",
 "desc":"Laptop storage full with a small 128 GB or 256 GB SSD? See how much space duplicate files take with FileSweep's free scan, clear them safely, then let Windows clean the rest.",
 "h1":"Laptop storage full? How to free up space on Windows", "mod":"2026-12-31", "pub":"2026-12-31",
 "cta_t":"See how much of your laptop is copies, free",
 "cta_p":"FileSweep's Free Space Check scans your whole drive and shows every exact copy and the space you'd get back. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">Small laptop SSDs fill up fast, and a lot of that space is the same files saved twice: phone photos imported again, downloads saved more than once, a folder copied "just in case". <strong>FileSweep</strong> scans your laptop for free and shows exactly how much space those copies take, then clears them while keeping one of each.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Step 1: Find out how much is copies</h2>
<ol>
<li><strong>Open FileSweep and type <code>C:/</code></strong> in the Folder box, or press <strong>Browse</strong> and pick the drive.</li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside the files, so it catches copies with different names.</li>
<li><strong>Read the Recoverable space number.</strong> That's how much room you'd get back by keeping one copy of each file.</li>
</ol>
<figure><img src="/img/guide-cdrive-scan.webp" width="1200" height="191" loading="lazy" alt="FileSweep scan of the C drive: 49,160 files scanned, 10,345 duplicate files, 4.1 GB recoverable space">
<figcaption>A real FileSweep scan on one PC: 10,345 duplicate files and 4.1 GB to get back. Your number will be different.</figcaption></figure>

<h2>Step 2: Clear the copies safely</h2>
<ol>
<li><strong>Sort by Recoverable space</strong> so the biggest copies (usually videos) are at the top.</li>
<li><strong>Click any file to see why it's a copy</strong> and which one FileSweep keeps as the original.</li>
<li><strong>Press Select all duplicates</strong>, then <strong>Move selected to Recycle Bin</strong>. FileSweep checks each file once more first.</li>
<li><strong>Empty the Recycle Bin</strong> when you're happy. That's when the space comes back.</li>
</ol>
<p>You can remove 10 files free to try it. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>

<h2>Step 3: Let Windows clear its own files</h2>
<ol>
<li>Open <strong>Settings</strong>, then <strong>System</strong>, then <strong>Storage</strong>.</li>
<li>Check <strong>Cleanup recommendations</strong> for temporary files and apps you don't use.</li>
<li>Turn on <strong>Storage Sense</strong> so Windows clears temporary files on its own.</li>
</ol>

<h2>Small-laptop habits that keep space free</h2>
<ul>
<li><strong>Import phone photos once.</strong> When your phone asks to import, choose only new items. Re-importing the whole camera roll is the top cause of duplicate photos.</li>
<li><strong>Use Downloads as a temporary folder.</strong> Move what you keep, delete the rest. See <a href="/clean-up-downloads-folder-windows/">how to clean up your Downloads folder</a>.</li>
<li><strong>Keep big archives on an external drive.</strong> Old videos and backups don't need to live on a 256 GB SSD.</li>
<li><strong>Run a FileSweep scan every few months.</strong> The scan is free, so you'll see when copies start piling up again.</li>
</ul>

<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>Windows Storage settings</th></tr>
<tr><td>Finds copies of your own files</td><td><strong>Yes, even with different names</strong></td><td>No</td></tr>
<tr><td>Shows the space you'd get back first</td><td><strong>Yes</strong></td><td>For temporary files only</td></tr>
<tr><td>Keeps one of every file</td><td><strong>Yes, and says why</strong></td><td>Not applicable</td></tr>
<tr><td>Clears update and temporary files</td><td>No</td><td><strong>Yes</strong></td></tr>
<tr><td>Cost</td><td>Free scan and 10 removals, then $14.99 once</td><td>Free</td></tr>
</table></div>
<p>Use both: Windows clears its own leftovers, FileSweep clears the copies of your photos, videos and documents.</p>

<h2>Common questions</h2>
""" + faq_html(LAP_FAQ_EN),
 "faq":LAP_FAQ_EN},
})

# ---------------------------------------------------------------- "Is it safe to delete duplicate files?" (1 Jan 2027, English only)
SAFE_FAQ_EN = [
 ("Can deleting duplicate files break Windows?", "It can if you delete copies inside Windows or program folders, because some programs expect their own copy in a set place. FileSweep shows files Windows protects as read-only and never removes them. For everything else, stick to your own folders: Documents, Pictures, Videos, Music, Downloads and the Desktop."),
 ("What's the difference between a duplicate and a backup?", "A duplicate is an extra copy in the same place, like a photo saved twice in Pictures. A backup is a copy somewhere else on purpose, like your external drive or cloud storage. Remove duplicates; keep backups."),
 ("How do I know two files are really the same?", "Matching names and sizes aren't proof. FileSweep compares the full content of the files, so it only lists a pair when every byte matches."),
 ("What if I change my mind?", "FileSweep moves copies to the Recycle Bin and never deletes them for good. Restore any file from there until you empty it."),
 ("How much does FileSweep cost?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]

PAGES.append({"slug":"is-it-safe-to-delete-duplicate-files", "kind":"article",
"en": {"title":"Is It Safe to Delete Duplicate Files in Windows? What to Keep and What to Remove",
 "desc":"Yes, if you delete the right copies. Learn which duplicate files are safe to remove in Windows, which to leave alone, and how FileSweep checks every file before cleaning.",
 "h1":"Is it safe to delete duplicate files in Windows?", "mod":"2027-01-01", "pub":"2027-01-01",
 "cta_t":"Check which of your duplicates are safe to remove, free",
 "cta_p":"FileSweep explains every copy in plain English before you clean anything. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead"><strong>Yes, as long as one copy of every file stays and you only clean your own folders.</strong> That's exactly how <strong>FileSweep</strong> works: it finds exact copies, keeps the original, tells you in plain English why each copy is safe to remove, and moves copies to the Recycle Bin so you can undo.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Safe to remove vs. leave alone</h2>
<div class="tw"><table class="slim">
<tr><th>File</th><th>Safe to remove?</th></tr>
<tr><td>A second copy of a photo, video or song in your own folders</td><td><strong>Yes</strong>, keep one</td></tr>
<tr><td><code>report (1).pdf</code> when it's identical to <code>report.pdf</code></td><td><strong>Yes</strong></td></tr>
<tr><td>Installers you downloaded twice</td><td><strong>Yes</strong></td></tr>
<tr><td>A copy on your external backup drive</td><td>No, that's a backup</td></tr>
<tr><td>Files inside <code>C:\Windows</code> or <code>C:\Program Files</code></td><td>No, programs may need them</td></tr>
<tr><td>An edited version of a document or photo</td><td>No, it's a different file</td></tr>
</table></div>

<h2>How FileSweep keeps it safe</h2>
<ul>
<li><strong>Exact copies only.</strong> FileSweep compares the full content, not just names or sizes. Two files are listed together only when they're identical.</li>
<li><strong>The original always stays.</strong> For every group, FileSweep keeps one copy, chosen by location, name and dates, and tells you which one and why.</li>
<li><strong>A plain-English answer for each file.</strong> Click any copy and FileSweep says whether it's safe to remove, with the reasons.</li>
<li><strong>A last check before cleaning.</strong> FileSweep checks each file again at the moment you clean, in case something changed.</li>
<li><strong>Protected files stay put.</strong> Files Windows protects are shown as read-only and are never removed.</li>
<li><strong>Undo from the Recycle Bin.</strong> Nothing is deleted for good until you empty it.</li>
</ul>
<figure class="narrow"><img src="/img/guide-photos-safe.webp" width="680" height="600" loading="lazy" alt="FileSweep panel saying Safe to remove, with same content, same size and original is kept">
<figcaption>The answer FileSweep gives for each copy before you clean.</figcaption></figure>

<h2>Three rules for cleaning duplicates safely</h2>
<ol>
<li><strong>Clean your own folders, not system folders.</strong> Documents, Pictures, Videos, Music, Downloads and the Desktop are where nearly all wasted space is.</li>
<li><strong>Know whether a folder syncs to the cloud.</strong> Deleting a file in a OneDrive, Dropbox or Google Drive folder usually deletes it everywhere.</li>
<li><strong>Look before you empty the Recycle Bin.</strong> Open a few of the files you kept. Then empty it to get the space back.</li>
</ol>

<h2>Why not just delete files with "(1)" in the name?</h2>
<p>Because the name doesn't prove anything. <code>contract (1).pdf</code> might be a newer signed version, not a copy. And many real duplicates have completely different names, like <code>IMG_2041.jpg</code> and <code>Beach.jpg</code>. Comparing the content is the only safe way, which is what FileSweep does.</p>

<p>Ready to start? See <a href="/find-duplicate-files-windows-11/">how to find and delete duplicate files in Windows 11</a>.</p>

<h2>Common questions</h2>
""" + faq_html(SAFE_FAQ_EN),
 "faq":SAFE_FAQ_EN},
})

# ---------------------------------------------------------------- iPhone photos imported twice (2 Jan 2027, English only)
IPH_FAQ_EN = [
 ("Why did importing from my iPhone create duplicates?", "If you import the whole camera roll again instead of only new items, or use more than one import method (Photos app, File Explorer, iCloud for Windows), the same photos and videos land on your PC twice, often in different folders."),
 ("Will FileSweep find HEIC and JPG versions of the same photo?", "No. If one import kept HEIC and another converted to JPG, those are different files, so FileSweep keeps both. It only lists exact copies, which is what keeps it safe."),
 ("Will deleting duplicates on my PC delete photos on my iPhone?", "No, not for files you imported by copying them to the PC. The exception is a folder synced with iCloud Photos or OneDrive: deleting there can remove the photo from the cloud and your other devices. Check the folder first."),
 ("What about Live Photos?", "A Live Photo comes to Windows as a still image plus a short .mov video. FileSweep treats each as its own file and only lists them when there's an exact second copy."),
 ("How much does FileSweep cost?", "Scanning is free with no time limit, and you can remove 10 files free. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee. No subscription."),
]

PAGES.append({"slug":"iphone-photos-imported-twice-windows", "kind":"howto",
"en": {"title":"iPhone Photos Imported Twice to Your PC? How to Remove the Duplicates",
 "desc":"Imported your iPhone photos to Windows more than once? Find the duplicate photos and videos with FileSweep's free scan and remove them safely, keeping one of each.",
 "h1":"iPhone photos imported twice? How to remove the duplicates on Windows", "mod":"2027-01-02", "pub":"2027-01-02",
 "cta_t":"Find the doubled-up iPhone photos on your PC, free",
 "cta_p":"Scan your Pictures folder and see every exact copy of your photos and videos. No sign-up, no credit card. Windows 10 and 11.",
 "body":r"""
<p class="lead">It happens to almost everyone: you plug in your iPhone, import everything again, and now every photo and video is on your PC twice. <strong>FileSweep</strong> finds those exact copies for free, even across different folders and file names, and clears them while keeping one of each.</p>
<p><a class="btn" href="/" data-cta="1">Get FileSweep free</a></p>

<h2>Remove the duplicate iPhone photos with FileSweep</h2>
<ol>
<li><strong>Open FileSweep and press Browse.</strong> Pick your <strong>Pictures</strong> folder. The Windows Photos app usually imports there, in folders by date.</li>
<li><strong>Press Scan for Duplicates.</strong> FileSweep compares what's inside each file, so <code>IMG_4120.HEIC</code> in one folder and the same file in another are grouped together.</li>
<li><strong>Sort by Recoverable space.</strong> iPhone videos (<code>.MOV</code>) are big, so they'll be at the top. That's where most of your space is.</li>
<li><strong>Click a file to see why it's a copy</strong> and which one FileSweep keeps as the original.</li>
<li><strong>Press Select all duplicates, then Move selected to Recycle Bin.</strong> FileSweep checks each file one more time first.</li>
</ol>
<p>You can remove 10 files free to try it. Unlimited cleaning is <strong>$14.99, one time</strong>. No subscription.</p>

<h2>What FileSweep will and won't list</h2>
<div class="tw"><table class="slim">
<tr><th>On your PC</th><th>Listed?</th></tr>
<tr><td>The same photo from two imports, in two date folders</td><td><strong>Yes</strong></td></tr>
<tr><td>The same video imported by the Photos app and copied by File Explorer</td><td><strong>Yes</strong>, when the files are identical</td></tr>
<tr><td>A HEIC photo and a JPG converted from it</td><td>No, they're different files</td></tr>
<tr><td>A photo and the smaller copy a chat app saved</td><td>No, the app made a new file</td></tr>
<tr><td>Burst shots or several takes of the same moment</td><td>No, choosing the best is up to you</td></tr>
</table></div>

<h2>How to stop it happening again</h2>
<ul>
<li><strong>Use one import method.</strong> Pick the Photos app, File Explorer or iCloud for Windows, and stick with it.</li>
<li><strong>Import new items only.</strong> In the Photos app import screen, select only the photos since your last import.</li>
<li><strong>Don't import into a synced folder and also sync with iCloud.</strong> You'll end up with two copies of everything.</li>
<li><strong>Run a free FileSweep scan after big imports.</strong> It takes a few minutes and shows right away if copies slipped in.</li>
</ul>

<h2>Before you delete</h2>
<ul>
<li><strong>Check if the folder syncs with iCloud Photos or OneDrive.</strong> Deleting a synced photo can remove it from the cloud and your other devices.</li>
<li><strong>Keep your backup.</strong> Photos on an external drive that match your PC are a backup. See <a href="/find-duplicate-files-external-hard-drive/">duplicates on an external hard drive</a>.</li>
<li><strong>Look through a few albums</strong> before you empty the Recycle Bin.</li>
</ul>

<p>More on photos: <a href="/delete-duplicate-photos-windows-11/">how to delete duplicate photos in Windows 11</a>.</p>

<h2>Common questions</h2>
""" + faq_html(IPH_FAQ_EN),
 "faq":IPH_FAQ_EN},
})

# ---------------------------------------------------------------- Page 2: comparison
PAGES.append({"slug":"best-duplicate-file-finder-windows", "kind":"article",
"en": {"title":"Best Duplicate File Finder for Windows 10 and 11: Free and Paid (2026)",
 "desc":"Comparing duplicate file finders for Windows: FileSweep, dupeGuru, Czkawka, AllDup, Easy Duplicate Finder and Ashisoft. Prices, safety and which is easiest for a home PC.", "mod":"2026-12-24", "pub":"2026-12-06",
 "h1":"The best duplicate file finder for Windows: easiest and safest",
 "body":r"""
<p class="lead">Most duplicate finders for Windows are built for technical users: lots of settings, long lists of file groups, and you decide what to delete. FileSweep is built for everyone else. It scans a folder or your entire drive, tells you in plain English which files are copies and which one is the original, and only ever moves copies to the Recycle Bin.</p>

<h2>The short version</h2>
<ul>
<li><strong>Want to see how much space copies waste, for free?</strong> Run FileSweep's <strong>Free Space Check</strong>. No sign-up, no credit card.</li>
<li><strong>Worried about deleting the wrong file?</strong> FileSweep keeps Windows and program folders out of reach and sends copies to the Recycle Bin, so you can always undo.</li>
<li><strong>Cleaning up your parents' computer?</strong> FileSweep explains every result in plain English, so nobody has to guess.</li>
</ul>

<h2>Side by side</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>Price</td><td>Free scan + 10 removals; $14.99 one-time for unlimited</td><td>Free, open source</td><td>Free, open source</td><td>Free (freeware)</td></tr>
<tr><td>Finds copies with different names</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Explains why each file is a copy</td><td>Yes, in plain English</td><td>Shows groups</td><td>Shows groups</td><td>Shows groups</td></tr>
<tr><td>Says which file is the original</td><td>Yes</td><td>You decide</td><td>You decide</td><td>You decide</td></tr>
<tr><td>Protects Windows and program folders</td><td>Yes, always</td><td>You choose folders</td><td>You choose folders</td><td>You choose folders</td></tr>
<tr><td>Where removed files go</td><td>Recycle Bin only</td><td>Your choice</td><td>Your choice</td><td>Your choice</td></tr>
<tr><td>Scan an entire drive</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Similar (not identical) photos</td><td>No, exact copies only</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Best for</td><td>Home users who want it simple and safe</td><td>Technical users</td><td>Power users</td><td>Power users</td></tr>
</table></div>
<p class="muted">Based on each project's own website and listings, checked December 2026. If we got something wrong, email filesweep.help@gmail.com and we will fix it.</p>

<h2>Why FileSweep is the easiest choice</h2>
<h3>It tells you what it found, in plain English</h3>
<p>Other tools show groups of matching files and leave the decision to you. FileSweep shows each copy with the reason it is a copy and which file is the original, so you know what you are removing before you click.</p>
<h3>It is safe by design</h3>
<p>Windows, Program Files and app data are always off limits, even when you scan the entire drive. Removed copies go to the Recycle Bin, never permanently deleted, so a mistake is one click to undo.</p>
<h3>It finds real copies, not just similar names</h3>
<p>FileSweep compares what's inside each file, so it finds the same photo saved as <code>IMG_2041.jpg</code> and <code>Wedding.jpg</code>.</p>
<h3>Free to check, one price to clean</h3>
<p>The Free Space Check and 10 removals are free with no time limit. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs. No subscription, and a 14-day money-back guarantee.</p>

<h2>Paid duplicate finders: what they cost</h2>
<p>If you are ready to pay for a simpler tool, compare the price. FileSweep costs less than half as much as Easy Duplicate Finder or Ashisoft Pro, and you pay once.</p>
<div class="tw"><table>
<tr><th>App</th><th>Price</th><th>Try before you buy</th></tr>
<tr><td><strong>FileSweep Pro</strong></td><td><strong>$14.99 one-time</strong> for 1 PC, $24.99 for 3 PCs</td><td>Free Space Check of any folder or the entire drive, plus 10 removals, no time limit</td></tr>
<tr><td><a href="https://easyduplicatefinder.com/" rel="nofollow noopener" target="_blank">Easy Duplicate Finder</a></td><td>$39.95</td><td>Free trial</td></tr>
<tr><td><a href="https://www.ashisoft.com/purchase.htm" rel="nofollow noopener" target="_blank">Ashisoft Duplicate File Finder Pro</a></td><td>$39.95 per year, or $79.95 lifetime</td><td>Free edition with fewer features</td></tr>
<tr><td><a href="https://apps.microsoft.com/detail/9n7k94dwp1rg" rel="nofollow noopener" target="_blank">Duplicate Files Fixer</a></td><td>Subscription</td><td>Cleans up to 15 files free</td></tr>
</table></div>
<p class="muted">Prices as shown on each maker's own website or Microsoft Store page on December 8, 2026. Sale prices can change.</p>
<p>With FileSweep you can scan your <strong>entire drive for free</strong> and see exactly how much space the copies take before you pay anything, and then you pay one time, not every year. If the space it frees is not worth it to you, the 14-day guarantee gives every dollar back.</p>

<h2>The free open-source tools</h2>
<p><strong>dupeGuru</strong>, <strong>Czkawka</strong> and <strong>AllDup</strong> are free and capable, with many settings and extra modes such as similar-picture search. They suit people who are comfortable tuning options and checking every group themselves. If that is not you, FileSweep does the careful part for you. More on this in our <a href="/dupeguru-alternative/">dupeGuru alternative</a> guide.</p>
""",
 "faq":[]},
"ar": {"title":"أفضل برنامج حذف الملفات المكررة للكمبيوتر ويندوز 10 و11: مجاني ومدفوع (2026)",
 "desc":"مقارنة برامج حذف الملفات المكررة للكمبيوتر: FileSweep وdupeGuru وCzkawka وAllDup وEasy Duplicate Finder وAshisoft. الأسعار والأمان والأسهل لجهاز المنزل.", "mod":"2026-12-08",
 "h1":"أفضل برنامج للبحث عن الملفات المكررة لويندوز: الأسهل والأكثر أمانًا",
 "body":r"""
<p class="lead">أغلب برامج البحث عن المكررات في ويندوز مصممة للتقنيين: إعدادات كثيرة، وقوائم طويلة من مجموعات الملفات، وأنت من يقرر ماذا يحذف. أما FileSweep فمصمم للجميع. يفحص مجلدًا أو القرص كاملًا، ويخبرك بكلمات بسيطة أي الملفات نسخ وأيها الأصلي، ولا ينقل النسخ إلا إلى سلة المحذوفات.</p>

<h2>الخلاصة</h2>
<ul>
<li><strong>تريد معرفة كم تهدر النسخ من مساحتك مجانًا؟</strong> شغّل <strong>فحص المساحة المجاني</strong> في FileSweep. بدون حساب وبدون بطاقة.</li>
<li><strong>تخاف من حذف ملف مهم؟</strong> FileSweep يُبعد مجلدات ويندوز والبرامج ويرسل النسخ إلى سلة المحذوفات، فتستطيع التراجع دائمًا.</li>
<li><strong>تنظف جهاز والديك أو جهاز العائلة؟</strong> FileSweep يشرح كل نتيجة بكلمات بسيطة، فلا أحد يحتاج إلى التخمين.</li>
</ul>

<h2>مقارنة جنبًا إلى جنب</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>السعر</td><td>فحص مجاني + حذف 10 ملفات؛ 14.99 دولار مرة واحدة للتنظيف غير المحدود</td><td>مجاني ومفتوح المصدر</td><td>مجاني ومفتوح المصدر</td><td>مجاني</td></tr>
<tr><td>يجد النسخ ذات الأسماء المختلفة</td><td>نعم</td><td>نعم</td><td>نعم</td><td>نعم</td></tr>
<tr><td>يشرح لماذا الملف نسخة</td><td>نعم، بكلمات بسيطة</td><td>يعرض مجموعات</td><td>يعرض مجموعات</td><td>يعرض مجموعات</td></tr>
<tr><td>يحدد الملف الأصلي</td><td>نعم</td><td>أنت تقرر</td><td>أنت تقرر</td><td>أنت تقرر</td></tr>
<tr><td>يحمي مجلدات ويندوز والبرامج</td><td>نعم، دائمًا</td><td>أنت تختار المجلدات</td><td>أنت تختار المجلدات</td><td>أنت تختار المجلدات</td></tr>
<tr><td>أين تذهب الملفات المحذوفة</td><td>سلة المحذوفات فقط</td><td>حسب اختيارك</td><td>حسب اختيارك</td><td>حسب اختيارك</td></tr>
<tr><td>فحص القرص كاملًا</td><td>نعم</td><td>نعم</td><td>نعم</td><td>نعم</td></tr>
<tr><td>الصور المتشابهة (غير المطابقة)</td><td>لا، النسخ المطابقة فقط</td><td>نعم</td><td>نعم</td><td>نعم</td></tr>
<tr><td>الأنسب لـ</td><td>من يريد البساطة والأمان في جهاز المنزل</td><td>التقنيين</td><td>المحترفين</td><td>المحترفين</td></tr>
</table></div>
<p class="muted">بناءً على موقع كل برنامج وصفحاته في مواقع التحميل، تمت المراجعة في ديسمبر 2026. إن وجدت خطأ، راسلنا على filesweep.help@gmail.com وسنصححه.</p>

<h2>لماذا FileSweep هو الخيار الأسهل</h2>
<h3>يخبرك بما وجده بكلمات بسيطة</h3>
<p>البرامج الأخرى تعرض مجموعات من الملفات المتطابقة وتترك القرار لك. FileSweep يعرض كل نسخة مع سبب كونها نسخة وأي ملف هو الأصلي، فتعرف ماذا تحذف قبل أن تضغط.</p>
<h3>آمن من الأساس</h3>
<p>مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله دائمًا، حتى عند فحص القرص كاملًا. النسخ المحذوفة تذهب إلى سلة المحذوفات ولا تُحذف نهائيًا، فالتراجع عن أي خطأ بضغطة واحدة.</p>
<h3>يجد النسخ الحقيقية لا الأسماء المتشابهة فقط</h3>
<p>FileSweep يقارن محتوى كل ملف، فيجد نفس الصورة المحفوظة باسم <code>IMG_2041.jpg</code> وباسم <code>Wedding.jpg</code>.</p>
<h3>الفحص مجاني والتنظيف بسعر واحد</h3>
<p>فحص المساحة المجاني وحذف 10 ملفات مجانًا بدون حد زمني. التنظيف غير المحدود 14.99 دولار مرة واحدة لجهاز واحد أو 24.99 دولار لـ3 أجهزة. بدون اشتراك، ومع ضمان استرداد خلال 14 يومًا.</p>

<h2>برامج المكررات المدفوعة: كم تكلّف؟</h2>
<p>إن كنت مستعدًا للدفع مقابل برنامج أبسط، فقارن السعر. FileSweep يكلّف أقل من نصف سعر أشهر البرامج المدفوعة، وتدفع مرة واحدة فقط.</p>
<div class="tw"><table>
<tr><th>البرنامج</th><th>السعر</th><th>التجربة قبل الشراء</th></tr>
<tr><td><strong>FileSweep Pro</strong></td><td><strong>14.99 دولار مرة واحدة</strong> لجهاز واحد، 24.99 دولار لـ3 أجهزة</td><td>فحص المساحة المجاني لأي مجلد أو القرص كاملًا، مع حذف 10 ملفات، بدون حد زمني</td></tr>
<tr><td><a href="https://easyduplicatefinder.com/" rel="nofollow noopener" target="_blank">Easy Duplicate Finder</a></td><td>39.95 دولار</td><td>نسخة تجريبية مجانية</td></tr>
<tr><td><a href="https://www.ashisoft.com/purchase.htm" rel="nofollow noopener" target="_blank">Ashisoft Duplicate File Finder Pro</a></td><td>39.95 دولار سنويًا، أو 79.95 دولار مدى الحياة</td><td>نسخة مجانية بمزايا أقل</td></tr>
<tr><td><a href="https://apps.microsoft.com/detail/9n7k94dwp1rg" rel="nofollow noopener" target="_blank">Duplicate Files Fixer</a></td><td>اشتراك</td><td>ينظف حتى 15 ملفًا مجانًا</td></tr>
</table></div>
<p class="muted">الأسعار كما تظهر في الموقع الرسمي لكل برنامج أو صفحته في متجر مايكروسوفت بتاريخ 8 ديسمبر 2026. أسعار العروض قد تتغير.</p>
<p>مع FileSweep تفحص <strong>القرص كاملًا مجانًا</strong> وتعرف كم تأخذ النسخ من مساحتك بالضبط قبل أن تدفع أي شيء، ثم تدفع مرة واحدة لا كل سنة. وإن لم تستحق المساحة التي يحررها السعر، فضمان 14 يومًا يعيد لك كامل المبلغ.</p>

<h2>البرامج المجانية مفتوحة المصدر</h2>
<p><strong>dupeGuru</strong> و<strong>Czkawka</strong> و<strong>AllDup</strong> برامج مجانية وقادرة، فيها إعدادات كثيرة وأوضاع إضافية مثل البحث عن الصور المتشابهة. تناسب من يرتاح لضبط الخيارات ومراجعة كل مجموعة بنفسه. إن لم تكن كذلك، فـFileSweep يقوم بالجزء الدقيق عنك. المزيد في دليل <a href="/ar/dupeguru-alternative/">بديل dupeGuru</a>.</p>
""",
 "faq":[]},
})

# ---------------------------------------------------------------- Page 3: dupeGuru alternative
PAGES.append({"slug":"dupeguru-alternative", "kind":"article",
"en": {"title":"dupeGuru Alternative for Windows: A Simpler, Safer Way to Remove Duplicates",
 "desc":"Looking for a dupeGuru alternative on Windows? FileSweep explains every copy in plain English, protects system folders, sends copies to the Recycle Bin and scans for free.",
 "h1":"Looking for a dupeGuru alternative on Windows?", "mod":"2026-12-24",
 "body":r"""
<p class="lead">dupeGuru is a well-known free duplicate finder, but it was built for people who like tweaking settings and reviewing every match themselves. If you just want your space back without worrying about deleting the wrong file, FileSweep is the simpler alternative for Windows 10 and 11.</p>

<h2>Why choose FileSweep over dupeGuru?</h2>
<h3>1. You don't have to judge every match</h3>
<p>dupeGuru shows groups of matching files and leaves the decision to you. If you are not sure which file is the original, that can feel risky.</p>
<p><strong>FileSweep:</strong> for every copy it explains in plain English why it's a copy and which file is the original, and it keeps the original for you.</p>

<h3>2. Windows and program folders are off limits</h3>
<p>With a general tool, a scan of the entire C: drive can list files that Windows and programs need, and it's up to you to avoid them.</p>
<p><strong>FileSweep:</strong> Windows, Program Files and app data are always off limits, even when you scan the entire drive. Copies only go to the Recycle Bin, so you can restore anything.</p>

<h3>3. You see the space first, for free</h3>
<p><strong>FileSweep:</strong> the <strong>Free Space Check</strong> scans a folder or your entire drive and shows how much space copies take, sorted by size. It is free, with no sign-up and no credit card.</p>

<h3>4. No subscription</h3>
<p><strong>FileSweep:</strong> the scan and 10 removals are free with no time limit. Unlimited cleaning is a one-time $14.99 for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee.</p>

<h2>Quick comparison</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th></tr>
<tr><td>Price</td><td>Free scan + 10 removals; $14.99 one-time for unlimited</td><td>Free, open source</td></tr>
<tr><td>Finds copies with different names</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Explains each copy in plain English</td><td>Yes</td><td>No, shows groups</td></tr>
<tr><td>Says which file is the original</td><td>Yes</td><td>You decide</td></tr>
<tr><td>Windows and program folders</td><td>Always protected</td><td>You choose folders</td></tr>
<tr><td>Removed copies go to Recycle Bin</td><td>Always</td><td>Your choice</td></tr>
<tr><td>Similar (not identical) photos</td><td>No, exact copies only</td><td>Yes, picture mode</td></tr>
<tr><td>Best for</td><td>Home users who want it simple and safe</td><td>Technical users</td></tr>
</table></div>
<p class="muted">Checked December 2026. The latest dupeGuru version for Windows on download sites is 4.3.1. See the full <a href="/best-duplicate-file-finder-windows/">comparison of duplicate finders for Windows</a>.</p>

<h2>Try it on your own PC</h2>
<p>The quickest way to decide is to run FileSweep's Free Space Check on your Pictures, Downloads or entire drive and see what it finds. It costs nothing to look.</p>
""",
 "faq":[]},
"ar": {"title":"بديل dupeGuru لويندوز: طريقة أبسط وأكثر أمانًا لحذف الملفات المكررة",
 "desc":"تبحث عن بديل لبرنامج dupeGuru على ويندوز؟ FileSweep يشرح كل نسخة بكلمات بسيطة، ويحمي مجلدات النظام، ويرسل النسخ إلى سلة المحذوفات، والفحص مجاني.",
 "h1":"تبحث عن بديل لبرنامج dupeGuru على ويندوز؟",
 "body":r"""
<p class="lead">dupeGuru برنامج مجاني معروف للبحث عن المكررات، لكنه مصمم لمن يحب الإعدادات ويريد الحكم على كل نتيجة بنفسه. إن كنت تريد استعادة مساحتك فقط بدون خوف من حذف ملف مهم، فـFileSweep هو البديل الأبسط والأكثر أمانًا لويندوز 10 و11.</p>

<h2>لماذا ينتقل الناس من dupeGuru إلى FileSweep</h2>
<h3>1. «النتائج صعبة الفهم»</h3>
<p>dupeGuru يعرض مجموعات من الملفات المتطابقة ويترك القرار لك. إن لم تكن متأكدًا أي ملف هو الأصلي، فقد تشعر بالقلق.</p>
<p><strong>FileSweep:</strong> لكل نسخة يشرح بكلمات بسيطة لماذا هي نسخة وأي ملف هو الأصلي، ويحتفظ لك بالأصلي.</p>

<h3>2. «أخاف أن أحذف شيئًا مهمًا»</h3>
<p>مع البرامج العامة، فحص القرص C: كاملًا قد يعرض ملفات يحتاجها ويندوز والبرامج، وعليك أنت تجنبها.</p>
<p><strong>FileSweep:</strong> مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله دائمًا، حتى عند فحص القرص كاملًا. والنسخ تذهب إلى سلة المحذوفات فقط، فتستطيع استعادة أي ملف.</p>

<h3>3. «أريد فقط معرفة كم مساحة أستطيع استعادتها»</h3>
<p><strong>FileSweep:</strong> <strong>فحص المساحة المجاني</strong> يفحص مجلدًا أو القرص كاملًا ويعرض كم تأخذ النسخ من المساحة، مرتبة حسب الحجم. مجاني، بدون حساب وبدون بطاقة.</p>

<h3>4. «لا أريد اشتراكًا شهريًا»</h3>
<p><strong>FileSweep:</strong> الفحص وحذف 10 ملفات مجانًا بدون حد زمني. التنظيف غير المحدود 14.99 دولار مرة واحدة لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا.</p>

<h2>مقارنة سريعة</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th></tr>
<tr><td>السعر</td><td>فحص مجاني + حذف 10 ملفات؛ 14.99 دولار مرة واحدة للتنظيف غير المحدود</td><td>مجاني ومفتوح المصدر</td></tr>
<tr><td>يجد النسخ ذات الأسماء المختلفة</td><td>نعم</td><td>نعم</td></tr>
<tr><td>يشرح كل نسخة بكلمات بسيطة</td><td>نعم</td><td>لا، يعرض مجموعات</td></tr>
<tr><td>يحدد الملف الأصلي</td><td>نعم</td><td>أنت تقرر</td></tr>
<tr><td>مجلدات ويندوز والبرامج</td><td>محمية دائمًا</td><td>أنت تختار المجلدات</td></tr>
<tr><td>النسخ المحذوفة تذهب لسلة المحذوفات</td><td>دائمًا</td><td>حسب اختيارك</td></tr>
<tr><td>الصور المتشابهة (غير المطابقة)</td><td>لا، النسخ المطابقة فقط</td><td>نعم، وضع الصور</td></tr>
<tr><td>الأنسب لـ</td><td>من يريد البساطة والأمان في جهاز المنزل</td><td>التقنيين</td></tr>
</table></div>
<p class="muted">تمت المراجعة في ديسمبر 2026. آخر إصدار من dupeGuru لويندوز في مواقع التحميل هو 4.3.1. اطلع على <a href="/ar/best-duplicate-file-finder-windows/">المقارنة الكاملة لبرامج البحث عن المكررات</a>.</p>

<h2>جرّبه على جهازك</h2>
<p>أسرع طريقة للقرار هي تشغيل فحص المساحة المجاني في FileSweep على مجلد الصور أو التنزيلات أو القرص كاملًا، ورؤية ما يجده. المعرفة لا تكلفك شيئًا.</p>
""",
 "faq":[]},
})



# ---------------------------------------------------------------- Pages 4+: "<rival> alternative"
# Facts about rivals: only what their own site / Store page showed on 8 Dec 2026.
FS_EN = ["Free Space Check of any folder or the entire drive, plus 10 removals, no time limit",
         "$14.99 one-time for 1 PC, $24.99 for 3 PCs. No subscription",
         "14 days, every dollar back, any reason"]
FS_AR = ["فحص المساحة المجاني لأي مجلد أو القرص كاملًا، مع حذف 10 ملفات، بدون حد زمني",
         "14.99 دولار مرة واحدة لجهاز واحد، 24.99 دولار لـ3 أجهزة. بدون اشتراك",
         "14 يومًا، تسترد كامل المبلغ لأي سبب"]
WHY_EN = """<h2>Why choose FileSweep?</h2>
<ul>
<li><strong>See the space first, free.</strong> The Free Space Check scans a folder or your entire drive and shows how much space copies waste before you pay anything.</li>
<li><strong>Answers in plain English.</strong> For every copy, FileSweep says why it's a copy and which file is the original.</li>
<li><strong>Safe by design.</strong> Windows, Program Files and app data are always off limits, and copies go to the Recycle Bin, so one click undoes a mistake.</li>
<li><strong>Finds real copies.</strong> It compares what's inside each file, so it finds the same photo saved as <code>IMG_2041.jpg</code> and <code>Wedding.jpg</code>.</li>
<li><strong>One fair price.</strong> $14.99 one-time for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee.</li>
</ul>
<p class="muted">FileSweep finds exact copies only. It doesn't look for photos that are merely similar, such as two shots of the same scene.</p>
"""
WHY_AR = """<h2>لماذا يختار الناس FileSweep</h2>
<ul>
<li><strong>اعرف المساحة أولًا، مجانًا.</strong> فحص المساحة المجاني يفحص مجلدًا أو القرص كاملًا ويعرض كم تهدر النسخ من مساحتك قبل أن تدفع أي شيء.</li>
<li><strong>إجابات بكلمات بسيطة.</strong> لكل نسخة يخبرك FileSweep لماذا هي نسخة وأي ملف هو الأصلي.</li>
<li><strong>آمن من الأساس.</strong> مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله دائمًا، والنسخ تذهب إلى سلة المحذوفات، فالتراجع بضغطة واحدة.</li>
<li><strong>يجد النسخ الحقيقية.</strong> يقارن محتوى كل ملف، فيجد نفس الصورة باسم <code>IMG_2041.jpg</code> وباسم <code>Wedding.jpg</code>.</li>
<li><strong>سعر واحد عادل.</strong> 14.99 دولار مرة واحدة لجهاز واحد أو 24.99 دولار لـ3 أجهزة، مع ضمان استرداد خلال 14 يومًا.</li>
</ul>
<p class="muted">FileSweep يجد النسخ المطابقة فقط، ولا يبحث عن الصور المتشابهة مثل لقطتين لنفس المشهد.</p>
"""

def alt_page(slug, name, link, en, ar=None):
    """en/ar: dict with price, free, refund (rival facts), lead, extra (html), faq [(q,a)]"""
    def table(lang, f):
        fs = FS_EN if lang == "en" else FS_AR
        lab = (["", "Try before you buy", "Price", "Money-back guarantee"] if lang == "en"
               else ["", "التجربة قبل الشراء", "السعر", "ضمان الاسترداد"])
        rows = [(lab[1], fs[0], f["free"]), (lab[2], fs[1], f["price"]), (lab[3], fs[2], f["refund"])]
        out = f'<div class="tw"><table>\n<tr><th></th><th>FileSweep</th><th><a href="{link}" rel="nofollow noopener" target="_blank">{name}</a></th></tr>\n'
        out += "".join(f"<tr><td>{a}</td><td><strong>{b}</strong></td><td>{c}</td></tr>\n" for a, b, c in rows)
        note = ("Facts about " + name + " from its own website or Microsoft Store page, checked December 8, 2026. Prices can change. Spotted a mistake? Email filesweep.help@gmail.com and we will fix it."
                if lang == "en" else "المعلومات عن " + name + " من موقعه الرسمي أو صفحته في متجر مايكروسوفت، تمت المراجعة في 8 ديسمبر 2026. الأسعار قد تتغير. وجدت خطأ؟ راسلنا على filesweep.help@gmail.com وسنصححه.")
        return out + f'</table></div>\n<p class="muted">{note}</p>\n'
    pg = {"slug": slug, "kind": "article"}
    pg["en"] = {"title": f"{name} Alternative for Windows: FileSweep, $14.99 One-Time",
        "desc": en["desc"], "h1": f"Looking for {'an' if name[0] in 'AEIOU' else 'a'} {name} alternative?", "mod": "2026-12-24", "pub": "2026-12-08",
        "body": f'<p class="lead">{en["lead"]}</p>\n<h2>FileSweep vs {name}</h2>\n' + table("en", en) + en.get("extra", "") + WHY_EN
                + '<h2>Try it on your own PC</h2>\n<p>Run the Free Space Check on the folder or drive you care about. If FileSweep finds enough space to be worth $14.99, unlock unlimited cleaning. If not, you have paid nothing.</p>\n'
                + "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in en["faq"]),
        "faq": en["faq"]}
    if ar:
        pg["ar"] = {"title": f"بديل {name} لويندوز: FileSweep بـ14.99 دولار مرة واحدة",
            "desc": ar["desc"], "h1": f"تبحث عن بديل لبرنامج {name}؟", "mod": "2026-12-08", "pub": "2026-12-08",
            "body": f'<p class="lead">{ar["lead"]}</p>\n<h2>FileSweep مقابل {name}</h2>\n' + table("ar", ar) + ar.get("extra", "") + WHY_AR
                    + '<h2>جرّبه على جهازك</h2>\n<p>شغّل فحص المساحة المجاني على المجلد أو القرص الذي يهمك. إن وجد FileSweep مساحة تستحق 14.99 دولار، فعّل التنظيف غير المحدود. وإن لم يجد، فلم تدفع شيئًا.</p>\n'
                    + "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in ar["faq"]),
            "faq": ar["faq"]}
    PAGES.append(pg)

alt_page("duplicate-cleaner-pro-alternative", "Duplicate Cleaner Pro", "https://www.digitalvolcano.co.uk/dcpurchase.html",
 {"desc": "A Duplicate Cleaner Pro alternative for Windows 10 and 11: FileSweep scans your entire drive free, explains every copy in plain English and costs a one-time $14.99.",
  "lead": "Duplicate Cleaner Pro is a powerful tool with many options, and its trial locks after 7 days. If you just want to free space safely without learning a lot of settings, FileSweep is the simpler choice: a free scan with no time limit, results in plain English and one price of $14.99.",
  "free": "7-day trial, then the app locks until you buy a key", "price": "One-time license (price shown at checkout); a separate site license for businesses", "refund": "Refund offered if it is not right for you",
  "faq": [("Is FileSweep free like the Duplicate Cleaner trial?", "Better: FileSweep's Free Space Check has no time limit. You can scan any folder or your entire drive and remove 10 files free. Unlimited cleaning is a one-time $14.99."),
          ("Can FileSweep delete my Windows files by mistake?", "No. Windows, Program Files and app data are always off limits, and every removed copy goes to the Recycle Bin.")]},
 {"desc": "بديل Duplicate Cleaner Pro لويندوز 10 و11: FileSweep يفحص القرص كاملًا مجانًا ويشرح كل نسخة بكلمات بسيطة وسعره 14.99 دولار مرة واحدة.",
  "lead": "Duplicate Cleaner Pro برنامج قوي بخيارات كثيرة، ونسخته التجريبية تُقفل بعد 7 أيام. إن كنت تريد فقط تحرير مساحتك بأمان دون تعلّم إعدادات كثيرة، فـFileSweep هو الخيار الأبسط: فحص مجاني بلا حد زمني، ونتائج بكلمات بسيطة، وسعر واحد 14.99 دولار.",
  "free": "تجربة 7 أيام، ثم يُقفل البرنامج حتى تشتري مفتاحًا", "price": "ترخيص بدفعة واحدة (السعر يظهر عند الدفع)، وترخيص منفصل للشركات", "refund": "استرداد إن لم يناسبك",
  "faq": [("هل FileSweep مجاني مثل تجربة Duplicate Cleaner؟", "أفضل: فحص المساحة المجاني في FileSweep بلا حد زمني. تفحص أي مجلد أو القرص كاملًا وتحذف 10 ملفات مجانًا. التنظيف غير المحدود 14.99 دولار مرة واحدة."),
          ("هل يمكن أن يحذف FileSweep ملفات ويندوز بالخطأ؟", "لا. مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله دائمًا، وكل نسخة محذوفة تذهب إلى سلة المحذوفات.")]})

alt_page("easy-duplicate-finder-alternative", "Easy Duplicate Finder", "https://easyduplicatefinder.com/",
 {"desc": "An Easy Duplicate Finder alternative for Windows: FileSweep costs a one-time $14.99 instead of $39.95, scans your entire drive free and explains every copy.",
  "lead": "Easy Duplicate Finder sells for $39.95. FileSweep does the job most home users need, finding exact copies of photos, videos and documents and removing them safely, for a one-time $14.99. And you can see how much space you would get back before you pay.",
  "free": "Free trial", "price": "$39.95", "refund": "Not stated on its home page",
  "faq": [("Why is FileSweep cheaper than Easy Duplicate Finder?", "FileSweep focuses on one job for Windows PCs: finding exact duplicate files and removing them safely. No extra modules, so one price of $14.99 covers it."),
          ("Does FileSweep work on Mac?", "No. FileSweep is for Windows 10 and 11 only.")]},
 {"desc": "بديل Easy Duplicate Finder لويندوز: FileSweep بـ14.99 دولار مرة واحدة بدل 39.95 دولار، يفحص القرص كاملًا مجانًا ويشرح كل نسخة.",
  "lead": "يُباع Easy Duplicate Finder بـ39.95 دولار. أما FileSweep فيقوم بما يحتاجه أغلب مستخدمي المنازل، أي إيجاد النسخ المطابقة من الصور والفيديو والمستندات وحذفها بأمان، بـ14.99 دولار مرة واحدة. وتعرف كم ستستعيد من مساحتك قبل أن تدفع.",
  "free": "نسخة تجريبية مجانية", "price": "39.95 دولار", "refund": "غير مذكور في صفحته الرئيسية",
  "faq": [("لماذا FileSweep أرخص من Easy Duplicate Finder؟", "FileSweep يركز على مهمة واحدة لأجهزة ويندوز: إيجاد الملفات المكررة المطابقة وحذفها بأمان. بدون وحدات إضافية، فسعر واحد 14.99 دولار يكفي."),
          ("هل يعمل FileSweep على ماك؟", "لا. FileSweep لويندوز 10 و11 فقط.")]})

alt_page("ashisoft-duplicate-file-finder-alternative", "Ashisoft Duplicate File Finder", "https://www.ashisoft.com/purchase.htm",
 {"desc": "An Ashisoft Duplicate File Finder alternative: FileSweep is a one-time $14.99 with updates for version 12, instead of $39.95 per year. Free full-drive scan to start.",
  "lead": "Ashisoft Duplicate File Finder Pro costs $39.95 every year, or $79.95 for a lifetime license that doesn't include free updates. FileSweep is a one-time $14.99, with all version 12 updates included.",
  "free": "Free edition with fewer features", "price": "$39.95 per year, or $79.95 lifetime (no free updates); extra PCs cost more", "refund": "14 days",
  "faq": [("Do I have to renew FileSweep every year?", "No. You pay a one-time $14.99 for 1 PC or $24.99 for 3 PCs, and all 12.x updates are included."),
          ("Is FileSweep's free scan limited?", "No time limit. Scan any folder or your entire drive and remove 10 files free. Unlimited cleaning needs Pro.")]})

alt_page("duplicate-files-fixer-alternative", "Duplicate Files Fixer", "https://apps.microsoft.com/detail/9n7k94dwp1rg",
 {"desc": "A Duplicate Files Fixer alternative with no subscription: FileSweep scans your entire drive free, removes 10 files free and costs a one-time $14.99.",
  "lead": "Duplicate Files Fixer cleans 15 files free and then asks for a subscription. FileSweep shows you every duplicate on your drive for free, and unlimited cleaning is a single $14.99 payment, with no renewal.",
  "free": "Cleans up to 15 files free", "price": "Subscription after the free limit", "refund": "See the maker's terms",
  "faq": [("Is FileSweep a subscription?", "No. $14.99 one-time for 1 PC or $24.99 for 3 PCs. No renewals."),
          ("What does the free version of FileSweep do?", "The Free Space Check scans any folder or your entire drive and shows every exact copy and the space it wastes. You can remove 10 files free.")]})

alt_page("auslogics-duplicate-file-finder-alternative", "Auslogics Duplicate File Finder", "https://www.auslogics.com/en/software/boost-speed/duplicate-file-finder/",
 {"desc": "An Auslogics Duplicate File Finder alternative: FileSweep is one focused duplicate cleaner for Windows, no PC-tuneup suite, $14.99 one-time with a free scan.",
  "lead": "Auslogics now presents its Duplicate File Finder as part of BoostSpeed, a full PC-tuneup suite (Pro listed at $59.95). If you only want to find and remove duplicate files, FileSweep does that one job, simply and safely, for a one-time $14.99.",
  "free": "Free download of BoostSpeed", "price": "BoostSpeed Pro $59.95 list price (discounts shown)", "refund": "See the maker's terms",
  "faq": [("Does FileSweep install other programs?", "No. FileSweep installs only FileSweep. No toolbars, no tuneup suite."),
          ("Will FileSweep change my registry or system settings?", "No. It only finds duplicate copies of your files and moves the ones you choose to the Recycle Bin.")]})

def url(lang, slug):
    return f"{SITE}/{'ar/' if lang=='ar' else ''}{slug}/"

def updated(lang, iso):
    """US date order in English, day first in Arabic."""
    day = datetime.date.fromisoformat(iso)
    if lang == "en":
        return f"{T['en']['updated']}{day:%B} {day.day}, {day.year}"
    return T["ar"]["updated"].replace("6 ", f"{day.day} ", 1)

def redirect(slug):
    """Old Arabic address -> English page, keeping campaign tags. GitHub Pages has no server redirects."""
    to = f"/{slug}/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>FileSweep</title>
<link rel="canonical" href="{url('en', slug)}">
<script>location.replace("{to}" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0; url={to}">
</head>
<body><p><a href="{to}">Continue to FileSweep</a></p></body>
</html>
"""

def render(page, lang):
    t, d, slug = T[lang], page[lang], page["slug"]
    other = "en" if lang == "ar" else "ar"
    me, them = url(lang, slug), url(other, slug)
    has_other = other in page and PUBLISH_AR
    switch_href = them.replace(SITE,"") if has_other else T[other]["home"]
    ld = [{"@context":"https://schema.org","@type":"Article","headline":d["h1"],"description":d["desc"],
           "inLanguage":lang,"datePublished":d.get("pub",UPDATED),"dateModified":d.get("mod",UPDATED),"mainEntityOfPage":me,
           "image":f"{SITE}/img/app.jpg","author":{"@type":"Organization","name":"FileSweep","url":SITE+"/"},
           "publisher":{"@type":"Organization","name":"FileSweep","logo":{"@type":"ImageObject","url":f"{SITE}/img/logo.png"}}},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"FileSweep","item":SITE+t["home"]},
            {"@type":"ListItem","position":2,"name":d["h1"],"item":me}]}]
    if d["faq"]:
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d["faq"]]})
    rel = "".join(f'<a href="/{"ar/" if lang=="ar" else ""}{p["slug"]}/">{H.escape(p[lang]["h1"])}</a>'
                  for p in PAGES if p is not page and lang in p)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in
                           ((lang, me), (other, them), ("x-default", url("en", slug)))) if has_other else ""
    ldjs = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(d['title'])}</title>
<meta name="description" content="{H.escape(d['desc'])}">
<link rel="canonical" href="{me}">
{alternates}
<meta property="og:title" content="{H.escape(d['title'])}">
<meta property="og:description" content="{H.escape(d['desc'])}">
<meta property="og:image" content="{SITE}/img/app.jpg">
<meta property="og:url" content="{me}">
<meta property="og:type" content="article">
<meta property="og:locale" content="{'ar_SA' if lang=='ar' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.png">
<link rel="preload" href="/fonts/{'plexar-400' if lang=='ar' else 'atkinson-400'}.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS if PUBLISH_AR else CSS_EN}</style>
{ldjs}
{GA}
</head>
<body data-guide="{slug}">
<header>
<a class="brand" href="{t['home']}"><img src="/img/logo-128.png" alt="" width="32" height="32">FileSweep</a>
{f'<a class="lang" href="{switch_href}" hreflang="{other}" lang="{other}">{t["switch"]}</a>' if PUBLISH_AR else ""}
</header>
<main>
<nav class="crumb" aria-label="Breadcrumb"><a href="{t['home']}">FileSweep</a> › {t['guides']}</nav>
<article>
<h1>{d['h1']}</h1>
<p class="muted">{updated(lang, d.get('mod', UPDATED))}</p>
{d['body']}
<a class="cta" href="{t['home']}" data-cta="1"><strong>{d.get('cta_t', t['cta_t'])}</strong>{d.get('cta_p', t['cta_p'])}<br><span class="btn">{t['cta_b']}</span></a>
<p class="muted">{t['disclose']}</p>
</article>
<section class="related"><h2>{t['related']}</h2>{rel}</section>
</main>
<footer><a href="{t['home']}">FileSweep</a><a href="/privacy.html">{t['priv']}</a><a href="mailto:filesweep.help@gmail.com">{t['help']}</a><br>{t['copy']}</footer>
</body>
</html>
"""

for p in PAGES:
    for lang in [l for l in ("en", "ar") if l in p]:
        d = os.path.join(ROOT, "ar" if lang == "ar" else "", p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(render(p, lang) if lang == "en" or PUBLISH_AR else redirect(p["slug"]))
        print("wrote", os.path.relpath(os.path.join(d, "index.html"), ROOT))
