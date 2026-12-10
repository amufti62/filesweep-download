#!/usr/bin/env python3
"""Builds the SEO guide pages in docs/ (English + Arabic). Run: python3 tools/build_guides.py"""
import json, os, html as H

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SITE = "https://filesweep.app"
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
  // Meta (Facebook) pixel: counts visits from Facebook / Instagram and Download / Buy clicks, so ads can be judged
  // and later optimised for downloads. Same rules as GA4: off for our own devices and automated browsers.
  // Also off on devices set to a European time zone (no ad cookies there without consent).
  window.META_PIXEL_ID = "";
  window.fsMeta = false;
  try {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
    const eu = tz.startsWith("Europe/") || ["Atlantic/Reykjavik","Atlantic/Canary","Atlantic/Madeira","Atlantic/Azores","Atlantic/Faroe"].includes(tz);
    window.fsMeta = /^\d{10,20}$/.test(window.META_PIXEL_ID) && !window.fsInternal && !eu;
  } catch (e) {}
  if (window.fsMeta) {
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;
    s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");
    fbq("init", window.META_PIXEL_ID);
    fbq("track", "PageView");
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
.cta span.btn{display:inline-block;margin-top:12px;background:#FFC24A;color:#161A3A;font-weight:700;padding:10px 18px;border-radius:999px}
.related{margin:30px 0}
.related a{display:block;margin:6px 0}
footer{border-top:1px solid #D9DFF3;margin-top:50px;padding:22px 0 40px;font-size:.9rem;color:#565C82}
footer a{color:#565C82;margin-inline-end:14px}
"""

T = {
 "en": {"dir":"ltr","home":"/","home_name":"Home","switch":"العربية","guides":"Guides","updated":"Updated 6 December 2026",
        "cta_t":"See how much space your duplicates take, free","cta_p":"FileSweep's Free Space Check scans a folder or a whole drive and shows every exact copy, with the reason it is safe to remove. No account, no card. Windows 10 and 11.",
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
<p>General duplicate finders show long lists of matching files and leave every decision to you. <a href="/best-duplicate-file-finder-windows/">See how they compare</a>.</p>
<p><strong>FileSweep</strong> (our app) is made for people who want it simple and safe:</p>
<ul>
<li>The <strong>Free Space Check</strong> scans any folder or your entire drive and shows how much space copies take, for free.</li>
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
<p>No. Windows 11 has Storage Sense and Disk Cleanup, but neither looks for duplicate personal files. You need File Explorer search, PowerShell or a separate app such as FileSweep, which has a free scan.</p>
<h3>Is it safe to delete duplicate files?</h3>
<p>It is safe to delete true copies of your own files (photos, videos, documents) as long as you keep one. Do not delete duplicates inside Windows or program folders. Deleting to the Recycle Bin first lets you undo a mistake.</p>
<h3>Will deleting duplicates make my PC faster?</h3>
<p>Usually not by itself. It frees disk space. A nearly full drive can cause problems with updates and new files, so the space helps, but duplicates are not a speed problem in themselves.</p>
""",
 "faq":[("Does Windows 11 have a duplicate file finder?","No. Windows 11 has Storage Sense and Disk Cleanup, but neither looks for duplicate personal files. You need File Explorer search, PowerShell or a separate app such as FileSweep, which has a free scan."),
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
<li><strong>نسخ صور الجوال</strong>: نقل الصور من الجوال إلى الكمبيوتر أكثر من مرة.</li>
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

# ---------------------------------------------------------------- Page 2: comparison
PAGES.append({"slug":"best-duplicate-file-finder-windows", "kind":"article",
"en": {"title":"Best Duplicate File Finder for Windows 10 and 11: Free and Paid (2026)",
 "desc":"Comparing duplicate file finders for Windows: FileSweep, dupeGuru, Czkawka, AllDup, Easy Duplicate Finder and Ashisoft. Prices, safety and which is easiest for a home PC.", "mod":"2026-12-08",
 "h1":"The best duplicate file finder for Windows: easiest and safest",
 "body":r"""
<p class="lead">Most duplicate finders for Windows are built for technical users: lots of settings, long lists of file groups, and you decide what to delete. FileSweep is built for everyone else. It scans a folder or your whole drive, tells you in plain words which files are copies and which one is the original, and only ever moves copies to the Recycle Bin.</p>

<h2>The short version</h2>
<ul>
<li><strong>Want to see how much space copies waste, for free?</strong> Run FileSweep's <strong>Free Space Check</strong>. No account, no card.</li>
<li><strong>Worried about deleting the wrong file?</strong> FileSweep keeps Windows and program folders out of reach and sends copies to the Recycle Bin, so you can always undo.</li>
<li><strong>Cleaning a parent's or family PC?</strong> FileSweep explains every result in plain words, so nobody has to guess.</li>
</ul>

<h2>Side by side</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th><th>Czkawka</th><th>AllDup</th></tr>
<tr><td>Price</td><td>Free scan + 10 removals; $14.99 once for unlimited</td><td>Free, open source</td><td>Free, open source</td><td>Free (freeware)</td></tr>
<tr><td>Finds copies with different names</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Explains why each file is a copy</td><td>Yes, in plain words</td><td>Shows groups</td><td>Shows groups</td><td>Shows groups</td></tr>
<tr><td>Says which file is the original</td><td>Yes</td><td>You decide</td><td>You decide</td><td>You decide</td></tr>
<tr><td>Protects Windows and program folders</td><td>Yes, always</td><td>You choose folders</td><td>You choose folders</td><td>You choose folders</td></tr>
<tr><td>Where removed files go</td><td>Recycle Bin only</td><td>Your choice</td><td>Your choice</td><td>Your choice</td></tr>
<tr><td>Scan a whole drive</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Similar (not identical) photos</td><td>No, exact copies only</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Best for</td><td>Home users who want it simple and safe</td><td>Technical users</td><td>Power users</td><td>Power users</td></tr>
</table></div>
<p class="muted">Based on each project's own website and listings, checked December 2026. If we got something wrong, email filesweep.help@gmail.com and we will fix it.</p>

<h2>Why FileSweep is the easiest choice</h2>
<h3>It tells you what it found, in plain words</h3>
<p>Other tools show groups of matching files and leave the decision to you. FileSweep shows each copy with the reason it is a copy and which file is the original, so you know what you are removing before you click.</p>
<h3>It is safe by design</h3>
<p>Windows, Program Files and app data are always kept out of reach, even when you scan the whole drive. Removed copies go to the Recycle Bin, never deleted for good, so a mistake is one click to undo.</p>
<h3>It finds real copies, not just similar names</h3>
<p>FileSweep compares what is inside each file, so it finds the same photo saved as <code>IMG_2041.jpg</code> and <code>Wedding.jpg</code>.</p>
<h3>Free to check, one price to clean</h3>
<p>The Free Space Check and 10 removals are free with no time limit. Unlimited cleaning is $14.99 once for 1 PC or $24.99 for 3 PCs. No subscription, and a 14-day money-back guarantee.</p>

<h2>Paid duplicate finders: what they cost</h2>
<p>If you are ready to pay for a simpler tool, compare the price. FileSweep costs less than half of the popular paid duplicate finders, and you pay once.</p>
<div class="tw"><table>
<tr><th>App</th><th>Price</th><th>Try before you buy</th></tr>
<tr><td><strong>FileSweep Pro</strong></td><td><strong>$14.99 once</strong> for 1 PC, $24.99 for 3 PCs</td><td>Free Space Check of any folder or the whole drive, plus 10 removals, no time limit</td></tr>
<tr><td><a href="https://easyduplicatefinder.com/" rel="nofollow noopener" target="_blank">Easy Duplicate Finder</a></td><td>$39.95</td><td>Free trial</td></tr>
<tr><td><a href="https://www.ashisoft.com/purchase.htm" rel="nofollow noopener" target="_blank">Ashisoft Duplicate File Finder Pro</a></td><td>$39.95 a year, or $79.95 lifetime</td><td>Free edition with fewer features</td></tr>
<tr><td><a href="https://apps.microsoft.com/detail/9n7k94dwp1rg" rel="nofollow noopener" target="_blank">Duplicate Files Fixer</a></td><td>Subscription</td><td>Cleans up to 15 files free</td></tr>
</table></div>
<p class="muted">Prices as shown on each maker's own website or Microsoft Store page on 8 December 2026. Sale prices can change.</p>
<p>With FileSweep you can scan your <strong>whole drive for free</strong> and see exactly how much space the copies take before you pay anything, and then you pay once, not every year. If the space it frees is not worth it to you, the 14-day guarantee gives every dollar back.</p>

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
 "desc":"Looking for a dupeGuru alternative on Windows? FileSweep explains every copy in plain words, protects system folders, sends copies to the Recycle Bin and scans for free.",
 "h1":"Looking for a dupeGuru alternative on Windows?",
 "body":r"""
<p class="lead">dupeGuru is a well-known free duplicate finder, but it was built for people who like settings and want to judge every match themselves. If you just want your space back without worrying about deleting the wrong file, FileSweep is the simpler, safer alternative for Windows 10 and 11.</p>

<h2>Why people switch from dupeGuru to FileSweep</h2>
<h3>1. "The results are hard to judge"</h3>
<p>dupeGuru shows groups of matching files and leaves the decision to you. If you are not sure which file is the original, that can feel risky.</p>
<p><strong>FileSweep:</strong> for every copy it explains in plain words why it is a copy and which file is the original, and it keeps the original for you.</p>

<h3>2. "I'm scared of deleting the wrong thing"</h3>
<p>With a general tool, a scan of the whole C: drive can list files that Windows and programs need, and it is up to you to avoid them.</p>
<p><strong>FileSweep:</strong> Windows, Program Files and app data are always kept out of reach, even when you scan the entire drive. Copies only go to the Recycle Bin, so you can restore anything.</p>

<h3>3. "I just want to know how much space I can get back"</h3>
<p><strong>FileSweep:</strong> the <strong>Free Space Check</strong> scans a folder or your whole drive and shows how much space copies take, sorted by size. It is free, with no account and no card.</p>

<h3>4. "I don't want a subscription"</h3>
<p><strong>FileSweep:</strong> the scan and 10 removals are free with no time limit. Unlimited cleaning is $14.99 once for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee.</p>

<h2>Quick comparison</h2>
<div class="tw"><table>
<tr><th></th><th>FileSweep</th><th>dupeGuru</th></tr>
<tr><td>Price</td><td>Free scan + 10 removals; $14.99 once for unlimited</td><td>Free, open source</td></tr>
<tr><td>Finds copies with different names</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Explains each copy in plain words</td><td>Yes</td><td>No, shows groups</td></tr>
<tr><td>Says which file is the original</td><td>Yes</td><td>You decide</td></tr>
<tr><td>Windows and program folders</td><td>Always protected</td><td>You choose folders</td></tr>
<tr><td>Removed copies go to Recycle Bin</td><td>Always</td><td>Your choice</td></tr>
<tr><td>Similar (not identical) photos</td><td>No, exact copies only</td><td>Yes, picture mode</td></tr>
<tr><td>Best for</td><td>Home users who want it simple and safe</td><td>Technical users</td></tr>
</table></div>
<p class="muted">Checked December 2026. The latest dupeGuru version for Windows on download sites is 4.3.1. See the full <a href="/best-duplicate-file-finder-windows/">comparison of duplicate finders for Windows</a>.</p>

<h2>Try it on your own PC</h2>
<p>The quickest way to decide is to run FileSweep's Free Space Check on your Pictures, Downloads or whole drive and see what it finds. It costs nothing to look.</p>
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
FS_EN = ["Free Space Check of any folder or the whole drive, plus 10 removals, no time limit",
         "$14.99 once for 1 PC, $24.99 for 3 PCs. No subscription",
         "14 days, every dollar back, any reason"]
FS_AR = ["فحص المساحة المجاني لأي مجلد أو القرص كاملًا، مع حذف 10 ملفات، بدون حد زمني",
         "14.99 دولار مرة واحدة لجهاز واحد، 24.99 دولار لـ3 أجهزة. بدون اشتراك",
         "14 يومًا، تسترد كامل المبلغ لأي سبب"]
WHY_EN = """<h2>Why people choose FileSweep</h2>
<ul>
<li><strong>See the space first, free.</strong> The Free Space Check scans a folder or your entire drive and shows how much space copies waste before you pay anything.</li>
<li><strong>Plain-word answers.</strong> For every copy, FileSweep says why it is a copy and which file is the original.</li>
<li><strong>Safe by design.</strong> Windows, Program Files and app data are always kept out of reach, and copies go to the Recycle Bin, so one click undoes a mistake.</li>
<li><strong>Finds real copies.</strong> It compares what is inside each file, so it finds the same photo saved as <code>IMG_2041.jpg</code> and <code>Wedding.jpg</code>.</li>
<li><strong>One fair price.</strong> $14.99 once for 1 PC or $24.99 for 3 PCs, with a 14-day money-back guarantee.</li>
</ul>
<p class="muted">FileSweep finds exact copies only. It does not look for photos that are merely similar, such as two shots of the same scene.</p>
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
        note = ("Facts about " + name + " from its own website or Microsoft Store page, checked 8 December 2026. Prices can change. Spotted a mistake? Email filesweep.help@gmail.com and we will fix it."
                if lang == "en" else "المعلومات عن " + name + " من موقعه الرسمي أو صفحته في متجر مايكروسوفت، تمت المراجعة في 8 ديسمبر 2026. الأسعار قد تتغير. وجدت خطأ؟ راسلنا على filesweep.help@gmail.com وسنصححه.")
        return out + f'</table></div>\n<p class="muted">{note}</p>\n'
    pg = {"slug": slug, "kind": "article"}
    pg["en"] = {"title": f"{name} Alternative for Windows: FileSweep, $14.99 Once",
        "desc": en["desc"], "h1": f"Looking for {'an' if name[0] in 'AEIOU' else 'a'} {name} alternative?", "mod": "2026-12-08", "pub": "2026-12-08",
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
 {"desc": "A Duplicate Cleaner Pro alternative for Windows 10 and 11: FileSweep scans your whole drive free, explains every copy in plain words and costs $14.99 once.",
  "lead": "Duplicate Cleaner Pro is a powerful tool with many options, and its trial locks after 7 days. If you just want to free space safely without learning a lot of settings, FileSweep is the simpler choice: a free scan with no time limit, plain-word results and one price of $14.99.",
  "free": "7-day trial, then the app locks until you buy a key", "price": "One-time license (price shown at checkout); a separate site license for businesses", "refund": "Refund offered if it is not right for you",
  "faq": [("Is FileSweep free like the Duplicate Cleaner trial?", "Better: FileSweep's Free Space Check has no time limit. You can scan any folder or your whole drive and remove 10 files free. Unlimited cleaning is $14.99 once."),
          ("Can FileSweep delete my Windows files by mistake?", "No. Windows, Program Files and app data are always kept out of reach, and every removed copy goes to the Recycle Bin.")]},
 {"desc": "بديل Duplicate Cleaner Pro لويندوز 10 و11: FileSweep يفحص القرص كاملًا مجانًا ويشرح كل نسخة بكلمات بسيطة وسعره 14.99 دولار مرة واحدة.",
  "lead": "Duplicate Cleaner Pro برنامج قوي بخيارات كثيرة، ونسخته التجريبية تُقفل بعد 7 أيام. إن كنت تريد فقط تحرير مساحتك بأمان دون تعلّم إعدادات كثيرة، فـFileSweep هو الخيار الأبسط: فحص مجاني بلا حد زمني، ونتائج بكلمات بسيطة، وسعر واحد 14.99 دولار.",
  "free": "تجربة 7 أيام، ثم يُقفل البرنامج حتى تشتري مفتاحًا", "price": "ترخيص بدفعة واحدة (السعر يظهر عند الدفع)، وترخيص منفصل للشركات", "refund": "استرداد إن لم يناسبك",
  "faq": [("هل FileSweep مجاني مثل تجربة Duplicate Cleaner؟", "أفضل: فحص المساحة المجاني في FileSweep بلا حد زمني. تفحص أي مجلد أو القرص كاملًا وتحذف 10 ملفات مجانًا. التنظيف غير المحدود 14.99 دولار مرة واحدة."),
          ("هل يمكن أن يحذف FileSweep ملفات ويندوز بالخطأ؟", "لا. مجلدات ويندوز والبرامج وبيانات التطبيقات بعيدة عن متناوله دائمًا، وكل نسخة محذوفة تذهب إلى سلة المحذوفات.")]})

alt_page("easy-duplicate-finder-alternative", "Easy Duplicate Finder", "https://easyduplicatefinder.com/",
 {"desc": "An Easy Duplicate Finder alternative for Windows: FileSweep costs $14.99 once instead of $39.95, scans your whole drive free and explains every copy.",
  "lead": "Easy Duplicate Finder sells for $39.95. FileSweep does the job most home users need, finding exact copies of photos, videos and documents and removing them safely, for $14.99 once. And you can see how much space you would get back before you pay.",
  "free": "Free trial", "price": "$39.95", "refund": "Not stated on its home page",
  "faq": [("Why is FileSweep cheaper than Easy Duplicate Finder?", "FileSweep focuses on one job for Windows PCs: finding exact duplicate files and removing them safely. No extra modules, so one price of $14.99 covers it."),
          ("Does FileSweep work on Mac?", "No. FileSweep is for Windows 10 and 11 only.")]},
 {"desc": "بديل Easy Duplicate Finder لويندوز: FileSweep بـ14.99 دولار مرة واحدة بدل 39.95 دولار، يفحص القرص كاملًا مجانًا ويشرح كل نسخة.",
  "lead": "يُباع Easy Duplicate Finder بـ39.95 دولار. أما FileSweep فيقوم بما يحتاجه أغلب مستخدمي المنازل، أي إيجاد النسخ المطابقة من الصور والفيديو والمستندات وحذفها بأمان، بـ14.99 دولار مرة واحدة. وتعرف كم ستستعيد من مساحتك قبل أن تدفع.",
  "free": "نسخة تجريبية مجانية", "price": "39.95 دولار", "refund": "غير مذكور في صفحته الرئيسية",
  "faq": [("لماذا FileSweep أرخص من Easy Duplicate Finder؟", "FileSweep يركز على مهمة واحدة لأجهزة ويندوز: إيجاد الملفات المكررة المطابقة وحذفها بأمان. بدون وحدات إضافية، فسعر واحد 14.99 دولار يكفي."),
          ("هل يعمل FileSweep على ماك؟", "لا. FileSweep لويندوز 10 و11 فقط.")]})

alt_page("ashisoft-duplicate-file-finder-alternative", "Ashisoft Duplicate File Finder", "https://www.ashisoft.com/purchase.htm",
 {"desc": "An Ashisoft Duplicate File Finder alternative: FileSweep is $14.99 once with updates for version 12, instead of $39.95 a year. Free whole-drive scan to start.",
  "lead": "Ashisoft Duplicate File Finder Pro costs $39.95 every year, or $79.95 for a lifetime license that does not include free updates. FileSweep is $14.99 once, with all version 12 updates included.",
  "free": "Free edition with fewer features", "price": "$39.95 a year, or $79.95 lifetime (no free updates); extra PCs cost more", "refund": "14 days",
  "faq": [("Do I have to renew FileSweep every year?", "No. You pay $14.99 once for 1 PC or $24.99 for 3 PCs, and all 12.x updates are included."),
          ("Is FileSweep's free scan limited?", "No time limit. Scan any folder or your whole drive and remove 10 files free. Unlimited cleaning needs Pro.")]})

alt_page("duplicate-files-fixer-alternative", "Duplicate Files Fixer", "https://apps.microsoft.com/detail/9n7k94dwp1rg",
 {"desc": "A Duplicate Files Fixer alternative with no subscription: FileSweep scans your whole drive free, removes 10 files free and costs $14.99 once.",
  "lead": "Duplicate Files Fixer cleans 15 files free and then asks for a subscription. FileSweep shows you every duplicate on your drive for free, and unlimited cleaning is a single $14.99 payment, with no renewal.",
  "free": "Cleans up to 15 files free", "price": "Subscription after the free limit", "refund": "See the maker's terms",
  "faq": [("Is FileSweep a subscription?", "No. $14.99 once for 1 PC or $24.99 for 3 PCs. No renewals."),
          ("What does the free version of FileSweep do?", "The Free Space Check scans any folder or your whole drive and shows every exact copy and the space it wastes. You can remove 10 files free.")]})

alt_page("auslogics-duplicate-file-finder-alternative", "Auslogics Duplicate File Finder", "https://www.auslogics.com/en/software/boost-speed/duplicate-file-finder/",
 {"desc": "An Auslogics Duplicate File Finder alternative: FileSweep is one focused duplicate cleaner for Windows, no PC-tuneup suite, $14.99 once with a free scan.",
  "lead": "Auslogics now presents its Duplicate File Finder as part of BoostSpeed, a full PC-tuneup suite (Pro listed at $59.95). If you only want to find and remove duplicate files, FileSweep does that one job, simply and safely, for $14.99 once.",
  "free": "Free download of BoostSpeed", "price": "BoostSpeed Pro $59.95 list price (discounts shown)", "refund": "See the maker's terms",
  "faq": [("Does FileSweep install other programs?", "No. FileSweep installs only FileSweep. No toolbars, no tuneup suite."),
          ("Will FileSweep change my registry or system settings?", "No. It only finds duplicate copies of your files and moves the ones you choose to the Recycle Bin.")]})

def url(lang, slug):
    return f"{SITE}/{'ar/' if lang=='ar' else ''}{slug}/"

def render(page, lang):
    t, d, slug = T[lang], page[lang], page["slug"]
    other = "en" if lang == "ar" else "ar"
    me, them = url(lang, slug), url(other, slug)
    has_other = other in page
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
{f'<link rel="alternate" hreflang="{other}" href="{them}">' if has_other else ""}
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
<a class="lang" href="{switch_href}" hreflang="{other}" lang="{other}">{t['switch']}</a>
</header>
<main>
<nav class="crumb" aria-label="Breadcrumb"><a href="{t['home']}">FileSweep</a> › {t['guides']}</nav>
<article>
<h1>{d['h1']}</h1>
<p class="muted">{t['updated'] if 'mod' not in d else ('Updated 8 December 2026' if lang=='en' else 'آخر تحديث: 8 ديسمبر 2026')}</p>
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
    for lang in [l for l in ("en", "ar") if l in p]:
        d = os.path.join(ROOT, "ar" if lang == "ar" else "", p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(render(p, lang))
        print("wrote", os.path.relpath(os.path.join(d, "index.html"), ROOT))
