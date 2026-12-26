"""First-party notices for the regional publications and a separate directory disclosure."""
from html import escape as e
from regional_designs import SPONSOR
from art import picture

ORG='Ursa Warrior Technology Sdn Bhd'
REGULATOR='https://daftar.pdp.gov.my/p_aduan'
PAGES={
 'privacy':('Privacy policy','Personal data notice','What this site saves, what an email shares and how to exercise your rights.'),
 'cookies':('Cookie policy','Cookies and device storage','You can read every article and use the calculators without turning on saved preferences.'),
 'terms':('Terms of use','Terms of use','How to use, share and quote our reporting, charts, photographs and RSS feeds.'),
 'disclaimer':('Disclaimer','Property and data disclaimer','Where an example ends and what to verify before making a property decision.'),
 'editorial':('Editorial policy','Reporting and corrections','How this publication handles evidence, sponsorship, automated tools and reader complaints.'),
 'contact':('Contact us','Contact the publication','Send a correction, flag a privacy concern or tell us about an accessibility issue.')
}
def info(r,lang='en'):
    label={'en':'General enquiries','ms':'Pertanyaan am','zh':'一般咨询'}[lang]
    link={'en':'Use the existing contact section','ms':'Gunakan bahagian hubungan sedia ada','zh':'前往现有联络栏'}[lang]
    target='./#about' if 'slug' in r else 'https://ursawarriortechnology.com/'
    return f'<address><b>{label} · {ORG}</b><a href="{target}">{link} →</a></address>'
def controls(pre,zh=False):
    lang='''<div class="choice-langs" aria-label="Language / Bahasa"><button lang="en" data-storelang="en">EN</button><button lang="ms" data-storelang="ms">BM</button><button lang="zh-Hans" data-storelang="zh">中文</button></div>'''
    links=f'<div class="notice-links"><a href="{pre}privacy.html" data-privacy-url data-i18="4">Privacy notice</a><a href="{pre}cookies.html" data-i18="5">How it works</a></div>'
    buttons='''<div class="choices"><button type="button" data-consent="decline" data-i18="3">Decline saving</button><button type="button" data-consent="allow" data-i18="2">Allow saving</button></div>'''
    return f'''<aside id="consent" hidden aria-labelledby="choiceTitle"><div class="settings-head"><b id="choiceTitle" data-i18="0">Cookies &amp; storage</b>{lang}<button type="button" data-dismiss aria-label="Read without choosing">×</button></div>
    <p data-i18="1"></p>{links}{buttons}</aside>
    <dialog id="data-settings" aria-labelledby="settingsTitle"><div class="settings-head"><h2 id="settingsTitle" data-i18="7">Cookie settings</h2>{lang}</div>
    <div id="storage-options"><strong data-consent-state></strong><p data-i18="8"></p><p data-i18="25"></p>{links}{buttons}
    <div class="reset-row"><button id="storage-clear" data-i18="12"></button><button id="storage-close" data-i18="16" autofocus>Close</button></div></div>
    <div id="erase-check" hidden><p data-i18="13"></p><div class="choices"><button id="erase-no" data-i18="15">Cancel</button><button id="erase-yes" data-i18="14">Delete</button></div></div></dialog>
    <div id="consent-status" role="status" hidden></div>'''
def manage():
    return '''<div class="manage"><b data-consent-state></b><button hidden data-storage-open data-i18="7">Cookie settings</button><noscript>JavaScript is off. This publication cannot save preferences. Use browser settings to clear site data.</noscript></div>'''
def footer(r,pre,zh=False):
    labels=['隐私政策','Cookie 政策','使用条款','免责声明','编辑方针','联系我们']
    links=''.join(f'<a href="{pre}{key}.html'+('#zh' if key=='privacy' and zh else '')+f'">{labels[i] if zh else val[0]}</a>' for i,(key,val) in enumerate(PAGES.items()))
    return f'''<footer class="imprint"><div class="frame"><a class="title-end" href="{pre}">{e(r["publication"])}</a>
    <button data-storage-open hidden data-i18="7">Cookie settings</button></div>
    <nav class="frame policy-links" aria-label="Policies and contact">{links}<a lang="ms" href="{pre}privacy.html#bm">Notis privasi</a></nav>
    <div class="frame legal-base"><span>© 2026 {e(r["publication"])} · {'照片依所列许可使用' if zh else 'Photo licences as credited'}</span><span>{SPONSOR}</span></div></footer>'''+controls(pre,zh)
def privacy(r,hub=False):
    name=e(r['publication'])
    host='GitHub Pages' if hub else 'ChatGPT Sites'
    en=('Directory searches run in this page. Its code does not store queries, set cookies, track readers or load advertising. Each linked publication has its own device settings and notice.' if hub else
        'Our code sets no advertising or analytics cookies. If you make a storage choice, this browser remembers it for 180 days. Only with permission does it retain the selected area, article paths and revision codes, and figures you choose to save in the calculators. These stay in this browser. Decline or withdraw to remove earlier saves. Without permission, new selections last only on the current page.')
    ms=('Carian direktori dilakukan pada halaman ini. Kodnya tidak menyimpan carian, menetapkan kuki, menjejak pembaca atau memuatkan iklan. Setiap penerbitan yang dipautkan mempunyai notis dan tetapan sendiri.' if hub else
        'Kod kami tidak menetapkan kuki pengiklanan atau analitik. Pelayar menyimpan pilihan storan anda selama 180 hari. Hanya dengan izin anda, pelayar menyimpan kawasan pilihan, alamat artikel dan kod semakan serta angka kalkulator yang anda pilih untuk disimpan. Semuanya kekal dalam pelayar ini. Menolak atau menarik balik izin memadam simpanan lama. Tanpa izin, pilihan baharu hanya kekal pada halaman semasa.')
    cn=('目录搜索只在当前页面运行。目录代码不保存查询或设置 Cookie。各刊另有自己的设置。' if hub else '本站代码不设置广告或分析 Cookie。浏览器记住您的储存选择180天。只有您同意后，才会在本浏览器内保留所选地区、收藏文章和主动保存的预算。拒绝或撤回将删除旧记录。')
    settings='' if hub else '<p><a href="cookies.html">Cookie settings and storage details · Tetapan kuki dan butiran storan</a></p>'+manage()
    return f'''<nav class="lang-nav" aria-label="Notices"><a href="#en" lang="en">English</a><a href="#bm" lang="ms">Bahasa Malaysia</a><a href="#zh" lang="zh-Hans">中文摘要</a></nav>
    <section id="en" lang="en"><h2>Privacy at {name}</h2>
    <p>Reading is free. You do not have to sign in or send your name, phone number or financial details. {ORG} sponsors this publication and provides the general contact route below.</p>
    <h3>Opening a page</h3><p>Your browser sends technical information to {host} and its delivery and security providers. This can include your IP address, requested address, time, referring page and browser details. These requests are needed to deliver pages, prevent abuse and diagnose errors. Blocking them can prevent a page from loading. Providers may keep logs or use security cookies under their own policies.</p>
    <h3>On your device</h3><p>{en}</p>
    <h3>When you contact us</h3><p>Email links open your email app. Sending is voluntary. If you send a message, the recipient and email providers receive your email address, display name, message, attachments and delivery details. These may be used to respond, check evidence, resolve complaints and keep a record of corrections. Without enough information or a reply address, a request may be impossible to investigate or answer.</p>
    <p>Send only what is needed. Remove identity numbers, banking details and personal information about others. If you are under 18, ask a parent or guardian to handle personal submissions. State whether any material is offered for publication. Do not assume ordinary email is confidential.</p>
    <h3>Reporting, recipients and retention</h3><p>Public records, published accounts and attributed photographs may identify people in stories. Readers can see published material. Ask for a correction, review or removal using the contact below. A tip alone does not establish a fact.</p>
    <p>Depending on the request, relevant information may reach the people handling it, hosting or email providers, professional advisers, or authorities where law requires. Providers may process information outside Malaysia. Correspondence may be retained as needed to resolve the matter, document corrections and meet legal obligations. Provider retention periods vary. Published stories may remain in the archive.</p>
    <p>External links, your chosen sharing app and feed readers have their own privacy terms. A message does not sign you up for marketing. This site has no advertising pixel or data sales feature.</p>
    <h3>Your choices and rights</h3><p>Contact us to request access, correction, deletion or portability where applicable, limit use or disclosure, withdraw consent, object to direct marketing or complain. Give the publication name and only the details needed to locate the record. Identity checks and lawful exceptions may apply. We cannot inspect your local saves remotely. You can also <a href="{REGULATOR}">lodge a complaint with Malaysia’s Personal Data Protection Department</a>.</p>{info(r)}{settings}</section>
    <section id="bm" lang="ms"><h2>Notis perlindungan data peribadi</h2>
    <p>Anda boleh membaca {name} secara percuma tanpa mendaftar, memberikan nama, nombor telefon atau maklumat kewangan. {ORG} menaja penerbitan ini dan menyediakan saluran pertanyaan am di bawah.</p>
    <h3>Apabila halaman dibuka</h3><p>Pelayar menghantar maklumat teknikal kepada {host} serta penyedia perkhidmatan penghantaran dan keselamatannya. Maklumat ini mungkin termasuk alamat IP, alamat halaman, masa, halaman perujuk dan jenis pelayar. Maklumat diperlukan untuk memaparkan halaman, mencegah penyalahgunaan dan menyiasat ralat. Jika permintaan ini disekat, halaman mungkin tidak dapat dipaparkan. Penyedia mungkin menyimpan log atau menggunakan kuki keselamatan mengikut dasar masing-masing.</p>
    <h3>Pilihan pada peranti</h3><p>{ms}</p>
    <h3>Apabila anda menghubungi kami</h3><p>Pautan e-mel membuka aplikasi e-mel anda. Penghantaran adalah sukarela. Jika dihantar, penerima dan penyedia e-mel menerima alamat e-mel, nama paparan, mesej, lampiran dan butiran penghantaran. Maklumat ini digunakan untuk membalas, menyemak bukti, mengurus aduan dan merekodkan pembetulan. Tanpa maklumat atau alamat balasan yang mencukupi, permintaan mungkin tidak dapat disiasat atau dijawab.</p>
    <p>Berikan maklumat yang perlu sahaja. Padamkan nombor pengenalan, butiran bank dan data peribadi orang lain. Jika berumur bawah 18 tahun, minta ibu bapa atau penjaga mengurus penghantaran maklumat peribadi. Nyatakan jika bahan boleh diterbitkan. Kerahsiaan e-mel biasa tidak terjamin.</p>
    <h3>Pelaporan, penerima dan penyimpanan</h3><p>Rekod awam, laporan yang diterbitkan dan foto dengan kredit mungkin mengenal pasti individu dalam artikel. Pembaca boleh melihat bahan yang diterbitkan. Hubungi kami untuk semakan, pembetulan atau permintaan pemadaman. Maklumat awal perlu disahkan dahulu.</p>
    <p>Maklumat yang berkaitan mungkin didedahkan kepada pihak yang mengendalikan permintaan, penyedia pengehosan atau e-mel, penasihat profesional atau pihak berkuasa jika diwajibkan undang-undang. Data mungkin diproses di luar Malaysia. Surat-menyurat boleh disimpan selama yang diperlukan untuk menyelesaikan urusan, merekodkan pembetulan dan memenuhi keperluan undang-undang. Tempoh simpanan penyedia berbeza. Artikel mungkin kekal dalam arkib.</p>
    <p>Pautan luar, aplikasi perkongsian dan pembaca suapan mempunyai dasar privasi sendiri. Mesej anda tidak mendaftarkan anda untuk pemasaran. Tiada piksel iklan atau fungsi penjualan data pada laman ini.</p>
    <h3>Hak dan pilihan anda</h3><p>Hubungi kami untuk meminta akses, pembetulan, pemadaman atau kemudahalihan data jika berkenaan, mengehadkan penggunaan atau penzahiran, menarik balik persetujuan, membantah pemasaran langsung atau membuat aduan. Nyatakan nama penerbitan dan butiran minimum untuk mencari rekod. Pengesahan identiti dan pengecualian undang-undang mungkin terpakai. Kami tidak dapat melihat simpanan setempat anda dari jauh. Anda juga boleh <a href="{REGULATOR}">mengemukakan aduan kepada Jabatan Perlindungan Data Peribadi Malaysia</a>.</p>{info(r,'ms')}
    {'' if hub else '<p><a href="cookies.html#bm">Urus pilihan storan dan padam data</a></p>'}</section>
    <section id="zh" lang="zh-Hans"><h2>隐私声明摘要</h2><p>无需注册即可阅读。{cn} 托管和安全服务商可能处理 IP 地址、页面请求和访问时间。您自愿发送的电子邮件由赞助商 {ORG} 接收，用于处理咨询、核查和更正。服务商可能在马来西亚境外处理信息。</p><p>请勿发送身份证、银行资料或他人的私人信息。您可以联系我们查阅或更正资料、限制使用、撤回同意或投诉。完整内容请参阅英文与马来文版本。</p>{info(r,'zh')}{'' if hub else '<p><a href="cookies.html#zh">管理储存选择</a></p>'}</section>'''


def cookies(r):
    return f'''<nav class="lang-nav"><a href="#en">English</a><a href="#bm" lang="ms">Bahasa Malaysia</a><a href="#zh" lang="zh-Hans">中文</a></nav>{manage()}
    <section id="en"><h2>What the site remembers</h2><p>This publication uses browser local storage for your choice and, with permission, reader preferences. Unlike a cookie, local storage is not automatically sent with a page request. The publication code uses no analytics, remarketing, advertising cookies or cross-site identifiers. Your host or browser may use separate security and delivery controls.</p>
    <dl class="data-list"><dt>Choice · privacy</dt><dd>When you choose Allow or Decline, a dated preference and version are kept for 180 days to respect that decision. Closing the banner without choosing does not record a decision.</dd>
    <dt>Selected area · town</dt><dd>Reopens the area you selected in this publication.</dd><dt>Reading list · saved</dt><dd>Stores saved article paths and revision codes so you can see which stories have changed.</dd><dt>Comparisons · scenarios</dt><dd>Stores the figures you choose to save as A or B. These can include personal budget amounts. Anyone using this browser profile could see them.</dd></dl>
    <h3>Changing your mind</h3><p>Optional entries are off until you agree. With saving off, you can use the tools, but new saves last only on the current page. If you saved items before these settings existed, allowing saving restores them. Declining removes earlier saves. When a choice expires, stored entries are removed on the next visit.</p>
    <p>Use Cookie settings in the footer to change your choice or delete all four entries for this publication. This does not clear unrelated sites or email. If storage is blocked, use your browser’s site data controls. Your choice does not transfer to another title, domain, browser or device.</p></section>
    <section id="bm" lang="ms"><h2>Kuki dan storan pelayar</h2><p>Kod penerbitan ini tidak menggunakan kuki pengiklanan atau analitik. Penyedia pengehosan mungkin menggunakan kawalan keselamatan sendiri. Pelayar menyimpan pilihan benarkan atau tolak berserta tarikh dan versi selama 180 hari. Menutup sepanduk tanpa memilih tidak menyimpan keputusan.</p><p>Jika dibenarkan, kawasan pilihan, artikel tersimpan, kod semakan dan angka bajet yang disimpan sebagai A atau B akan kekal dalam pelayar ini. Pada peranti bersama, orang lain mungkin dapat melihatnya. Tanpa izin, simpanan baharu hanya bertahan pada halaman semasa.</p><p>Jika anda membenarkan storan, simpanan lama akan dipulihkan. Jika anda menolak, simpanan lama akan dipadam. Data yang tamat tempoh dipadam apabila anda kembali. Gunakan tetapan di bawah untuk mengubah pilihan atau memadam semua data pilihan penerbitan ini. Jika storan disekat, gunakan tetapan pelayar anda.</p><button data-storage-open hidden>Tetapan kuki</button></section>
    <section id="zh" lang="zh-Hans"><h2>Cookie 与浏览器储存</h2><p>允许或拒绝的决定保留180天。关闭横幅不会记录决定。网站代码不设置广告或分析 Cookie。允许后，本刊会在此浏览器内恢复旧记录并保留您选择的地区、收藏文章和主动保存的预算。共用设备上的其他人可能看到这些资料。拒绝会删除此前记录，新选择只在本页有效。选择过期后，下次访问时清除记录。您可随时更改选择或删除记录。</p><button data-storage-open hidden>更改设置</button></section>'''

def terms(r):
    return f'''<h2>Reading and sharing</h2><p>{e(r["publication"])} provides free regional reporting and illustrative tools. You can read without an account, share links and add the public feeds to a reader. We do not take bookings, receive deposits or approve financing on this site.</p>
    <h2>Copyright and licences</h2><p>Original material belongs to its respective rights holders. When quoting a short extract, identify the title, author where credited, publication date and article link. Seek permission to republish full articles, translations or graphics unless an applicable licence or law permits that use.</p>
    <p>Open Photo credit next to a photograph or Market photo credits on the homepage to find the source, creator and licence. Follow the licence for that particular image, including attribution and any share-alike or modification requirements. Third-party data, logos and documents retain their own terms.</p>
    <h2>Responsible use</h2><p>Do not impersonate the publication, present our calculations as official valuations, use our name to solicit payments or interfere with access. Send only material you have the right to share. Identify restrictions on publication before sending sensitive details.</p>
    <h2>Third parties and changes</h2><p>Other sites, RSS readers, sharing tools and email services have their own terms. Links provide context and do not guarantee accuracy, safety or endorsement. Access, features and articles may change. Updated terms will carry their effective date.</p>
    <p>Malaysian law applies subject to any mandatory protections available to you. Nothing here removes a right or remedy that cannot lawfully be excluded. See the <a href="disclaimer.html">property disclaimer</a> and <a href="privacy.html">privacy notice</a>.</p>'''

CASES={
 'kuala-lumpur':'Check the bus operator’s current timetable and test the door-to-door journey. A published interval cannot guarantee a connection or a school pickup.',
 'selangor':'A rent shown for a state scheme is conditional on the scheme, unit and eligibility. Check availability and charges with the administrator before arranging a move.',
 'johor':'Cross-border travel examples depend on shifts, exchange rates, eligibility and transfer times. Confirm both sides of the journey before committing to a lease.',
 'penang':'Island and mainland medians combine different neighbourhoods and homes. Compare floor area, tenure and access needs before counting potential savings.',
 'kedah-perlis':'An announced factory expansion or proposed housing project does not guarantee jobs, completion or tenants. Check the dated approval and actual delivery stage.',
 'perak':'A blank portal result cannot establish that a title is missing. Verify identifiers, tenure, restrictions and ownership with the relevant land office and a qualified adviser.',
 'negeri-sembilan-melaka':'Train times are scheduled journeys, excluding travel to the station and delays. A handover ceremony alone cannot confirm vacant possession for a particular buyer.',
 'east-coast':'River levels depend on the exact gauge, river, district and time. Never use an article or screenshot to decide whether it is safe to travel or delay evacuation.',
 'sabah-labuan':'Water repair notices can change and ferry schedules do not establish available vehicle space. Confirm the street, repair status or sailing directly with the provider.',
 'sarawak':'The average, median and sales rate describe different things. Check dates, property type and supply in the relevant district. Confirm land rights and assistance eligibility with the agency responsible.'
}
def disclaimer(r):
    return f'''<h2>Before you act in {e(r['name'])}</h2><p>{CASES[r['slug']]}</p>
    <h2>Property decisions</h2><p>This publication offers general information. It does not provide personal financial, investment, legal, tax, engineering or valuation advice. An article is neither a property offer nor a recommendation to buy, sell, rent or borrow. No price increase, return, approval or completion date is guaranteed.</p>
    <p>Before paying or signing, independently verify the owner and agent, title, project status, condition, fees and written terms. Consult an appropriately qualified Malaysian professional for your situation. Never send deposits, banking credentials or verification codes to this publication.</p>
    <h2>Data, photographs and calculators</h2><p>Check the date, geography, sample and source for each figure. Provisional data can change. Aggregates may include vacant land or different property types and do not establish what is available today. Examples use simplified assumptions. Real costs may include duty, financing, insurance, upkeep and travel.</p>
    <p>Regional and archive photos show local context. Unless a caption says otherwise, they do not identify the specific unit, event or people in the story. Compare translations against the original document when exact wording matters.</p>
    <h2>Safety and official notices</h2><p>This site does not issue live alerts. Follow current instructions from the authorities and emergency services. In immediate danger in Malaysia, call 999.</p><p>Found a mistake? <a href="contact.html#correction">Request a review</a>. Nothing here limits rights that cannot lawfully be excluded.</p>'''
def editorial(r):
    return f'''<h2>What we cover</h2><p>{e(r["publication"])} covers {e(r["name"])}. Our focus is {e(r["label"].lower())}. We use public records, statistical releases, agency notices and attributed reporting. A publication credit names the title responsible for a piece. It does not imply that a named expert reviewed it.</p>
    <h2>How to check a claim</h2><p>Open “Sources and reporting notes” on an article for the underlying links. We distinguish reported accounts, proposals and confirmed outcomes. An allegation is not a finding. A household example is a calculation, not an interview. Figures are tied to the stated period, which may be earlier than the publication date.</p>
    <h2>AI and translation</h2><p>AI assists with research, analysis, drafting, charts and translation. Errors can occur. A Chinese column may show a different worked example and a Bahasa Malaysia summary may be shorter. Prefer the source agency’s dated document for formal decisions.</p>
    <h2>Sponsorship and advertising</h2><p>{SPONSOR}. This title shares sponsorship with nine other regional publications. Sponsorship does not indicate endorsement by a public agency. Paid placements, affiliate arrangements or commissioned promotions should be identified beside the relevant content. Report a missing disclosure through the contact page.</p>
    <h2>Corrections and replies</h2><p>We welcome corrections and responses from people mentioned in coverage. Include the URL, passage, requested change and supporting evidence. Material corrections should identify what changed and when in the article or the <a href="./#about">edition update log</a>. Spelling and layout changes may be made without a separate note.</p><p><a href="contact.html#correction">Request a correction or right of reply →</a></p>'''
def contact(r):
    return f'''<p class="callout">For {e(r["publication"])}, use the <a href="./#about">existing contact links in About</a>. Include the publication name so the message reaches the right team. Your email app opens first. Only you can send the message.</p>
    <h2 id="correction">Corrections and complaints</h2><p>Choose “Request a correction”. Include the page URL, the sentence or chart in question, the correction you propose and a dated public source where possible. If a story concerns you, explain what you would like us to review.</p>
    <h2>Story suggestions</h2><p>Choose “Suggest a local story or offer an interview”. Tell us the district, when it happened, who can verify it and whether we may contact you. Remove unrelated personal details before sending anything.</p>
    <h2 id="rights">Privacy and copyright</h2><p>For a privacy request, identify the relevant page or earlier correspondence. To raise a copyright concern, include the original source, the material at issue and your authority to act. Use the existing contact route with “Privacy” or “Copyright” as the subject.</p>
    <p>Read the <a href="privacy.html">privacy notice</a> or <a href="privacy.html#bm" lang="ms">notis privasi</a> before sending personal information. Never email passwords, identification documents or banking details.</p>
    <h2 id="accessibility">Accessibility and technical help</h2><p>Report broken links, difficult text, inaccessible charts or keyboard problems through the same route. Include the page, device, browser and a description of what you were trying to do. You can request an alternative format without disclosing a medical condition.</p>
    <p><a href="./#about">Open the contact section →</a></p>'''
def render(r,shell):
    photos=r['reports'][:1]+[r['insight']]+r['articles']+r['archive']
    for (slug,(link,title,deck)),a in zip(PAGES.items(),photos,strict=True):
        rel=slug+'.html'
        nav=''.join(f'<a href="{key}.html"'+(' aria-current="page"' if key==slug else '')+'>'+e(value[0])+'</a>' for key,value in PAGES.items())
        body={'privacy':privacy,'cookies':cookies,'terms':terms,'disclaimer':disclaimer,'editorial':editorial,'contact':contact}[slug](r)
        main=f'''<main class="frame policy" id="content"><div class="policy-title"><a href="./">← {e(r["publication"])}</a><h1>{e(title)}</h1><p>{e(deck)}</p><time datetime="2026-12-26">Effective 26 December 2026</time></div>
        <div class="policy-grid"><aside><nav aria-label="Reader information">{nav}</nav>{picture(r,a['slug'])}</aside><div class="policy-body">{body}<a class="backtop" href="#content">Back to top ↑</a></div></div></main>'''
        yield rel,shell(r,'./',title+' | '+r['publication'],deck,main,'legal',rel,a['slug'])

def directory_notice():
    r={'publication':'Malaysia Property Press'}
    return f'''<section class="shell directory-info" id="directory-policies"><h2>Reader information</h2><details><summary>Privacy and cookies · Notis privasi · 隐私声明</summary>{privacy(r,True)}</details>
    <details><summary>Terms, disclaimer and corrections</summary><p>This directory links to ten regional publications sponsored by {ORG}. Each has its own policies and device controls. Search runs in the browser. No reader account is required. GitHub Pages hosts the directory and may process technical request information under its <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">privacy statement</a>.</p><p>Share links and credit the original publication. Check each photograph’s licence before reuse. Articles and examples are general information. Verify figures and time-sensitive notices directly with the relevant agency before acting. Use the publication’s Contact page to request a correction or report an accessibility issue. For the directory, use the <a href="https://ursawarriortechnology.com/">sponsor’s general contact route</a>.</p></details></section>'''
