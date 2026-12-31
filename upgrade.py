from pathlib import Path
import re

p = Path("index.html")
s = p.read_text(encoding="utf-8")

# 1) إضافة صلاحية حذف الرسائل
s = s.replace(
    "getDocs,query,orderBy,limit}",
    "getDocs,query,orderBy,limit,deleteDoc}"
)

# 2) أدوات التحكم والمفاجأة اليومية
visitor_end = '''    </form>
  </section>

  <section id="login"'''

visitor_new = '''    </form>
    <div class="daily-box">
      <div class="daily-icon">🎁</div>
      <h2>مفاجأة ميمي اليومية</h2>
      <p id="dailyText">هناك مفاجأة صغيرة تنتظرك 💗</p>
      <button type="button" id="dailyButton">افتحي مفاجأتك 🎀</button>
    </div>
  </section>

  <section id="login"'''

if visitor_end not in s:
    raise SystemExit("لم أجد مكان قسم الزوار. لم يتم تعديل الملف.")
s = s.replace(visitor_end, visitor_new, 1)

# 3) أزرار لوحة ميمي
inbox_start = '''  <section id="inbox" hidden>
    <h2>رسائل ميمي 💌</h2>
    <button id="refresh">تحديث الرسائل</button>'''

inbox_new = '''  <section id="inbox" hidden>
    <h2>رسائل ميمي 💌</h2>
    <div class="inbox-tools">
      <button type="button" id="showAll">كل الرسائل 💌</button>
      <button type="button" id="showFavorites">المفضلة ⭐</button>
    </div>
    <p id="inboxStats"></p>
    <button id="refresh">تحديث الرسائل</button>'''

if inbox_start not in s:
    raise SystemExit("لم أجد لوحة الرسائل. لم يتم تعديل الملف.")
s = s.replace(inbox_start, inbox_new, 1)

# 4) أزرار الموسيقى والوضع الليلي
main_end = '''  <p id="status" role="status"></p>'''

main_new = '''  <div class="site-tools">
    <button type="button" class="tool-button" id="themeToggle">🌙 الوضع الليلي</button>
    <button type="button" class="tool-button" id="musicToggle">🎵 تشغيل الموسيقى</button>
  </div>
  <p id="status" role="status"></p>'''

if main_end not in s:
    raise SystemExit("لم أجد مكان أدوات الموقع.")
s = s.replace(main_end, main_new, 1)

# 5) تصميم الإضافات
css = r"""
/* MIMI V2 - KAWAII DREAM */
.daily-box{
  margin:22px 0 8px;padding:18px 14px;border-radius:24px;
  background:linear-gradient(145deg,#fff0f7,#f4eaff,#eaf8ff);
  border:1px solid white;box-shadow:0 8px 25px #d99bc833;
}
.daily-icon{font-size:42px}
.daily-box h2{margin:7px 0}
.daily-box p{margin:6px 0}
.inbox-tools,.site-tools{
  display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:12px 0;
}
.inbox-tools button,.site-tools button,.tool-button{
  width:100%;margin:0;padding:12px 7px;font-size:13px;
}
.site-tools{margin-top:18px}
.letter-list{display:grid;gap:14px;margin-top:16px}
.letter-card{
  padding:0;overflow:hidden;border:2px solid white;
  border-radius:22px;background:#fff5fb;
  box-shadow:0 8px 22px #d99bc833;
}
.letter-cover{
  display:block;width:100%;margin:0;padding:18px 12px;
  border:0;border-radius:0;background:transparent;
  color:#a85e91;box-shadow:none;text-align:center;
}
.letter-cover .gift{display:block;font-size:40px;margin-bottom:6px}
.letter-cover small{display:block;color:#bd8aaf;margin-top:6px}
.letter-content{
  display:none;padding:17px;background:#fff;
  color:#795575;text-align:right;white-space:pre-wrap;
  overflow-wrap:anywhere;line-height:2;border-top:1px dashed #e9afd0;
}
.letter-card.open .letter-content{display:block}
.letter-actions{display:flex;gap:8px;padding:10px}
.letter-actions button{
  flex:1;width:auto;margin:0;padding:10px;font-size:13px;
}
.letter-actions .delete-letter{background:#e9a1b8}
.new-tag{
  display:inline-block;background:#ff8fbd;color:white;
  border-radius:20px;padding:3px 9px;font-size:11px;margin-right:5px;
}
#inboxStats{font-size:13px}
body.dark{
  background:linear-gradient(145deg,#211a32,#34233e,#172d43);
  color:#fce5f2;
}
body.dark main{
  background:linear-gradient(145deg,#35263deF,#29283feF);
  border-color:#684d70;
}
body.dark h1,body.dark h2,body.dark p,
body.dark #status,body.dark #inboxStats{color:#ffd8ed}
body.dark .daily-box{background:linear-gradient(145deg,#50334f,#37334f)}
body.dark .letter-card{background:#44334e;border-color:#775b7d}
body.dark .letter-cover{color:#ffe1f1}
body.dark .letter-content{background:#30283c;color:#ffe7f4}
body.dark textarea,body.dark input{background:#45394f;color:white;border-color:#765b80}
body.dark .link{background:#594565;color:white}
@media(max-width:380px){
  main{padding:24px 15px}
  .inbox-tools,.site-tools{gap:6px}
}
"""

if "MIMI V2 - KAWAII DREAM" not in s:
    s = s.replace("</style>", css + "\n</style>", 1)

# 6) استبدال دالة تحميل الرسائل
new_load = r'''
const FAVORITES_KEY = "mimi_favorites_v2";
const READ_KEY = "mimi_read_v2";

function getSaved(key){
  try { return JSON.parse(localStorage.getItem(key) || "[]"); }
  catch { return []; }
}
function saveSaved(key, values){
  localStorage.setItem(key, JSON.stringify(values));
}

async function load(favoritesOnly=false){
  $("messages").replaceChildren();
  $("messages").className="letter-list";
  status("جاري تجهيز رسائل ميمي...");

  try{
    const snap=await getDocs(query(
      collection(db,"messages"),orderBy("createdAt","desc"),limit(100)
    ));

    const favorites=getSaved(FAVORITES_KEY);
    const read=getSaved(READ_KEY);
    const unread=snap.docs.filter(d=>!read.includes(d.id)).length;

    $("inboxStats").textContent =
      "📩 إجمالي الرسائل: "+snap.size+" | 🆕 الجديدة: "+unread+
      " | ⭐ المفضلة: "+favorites.length;

    let shown=0;

    snap.forEach(docSnap=>{
      const data=docSnap.data();
      const isFavorite=favorites.includes(docSnap.id);
      const isRead=read.includes(docSnap.id);

      if(favoritesOnly && !isFavorite) return;
      shown++;

      const card=document.createElement("article");
      card.className="letter-card";

      const cover=document.createElement("button");
      cover.type="button";
      cover.className="letter-cover";

      const gift=document.createElement("span");
      gift.className="gift";
      gift.textContent="💌";

      const title=document.createElement("strong");
      title.textContent="رسالة سرية لميمي";

      if(!isRead){
        const tag=document.createElement("span");
        tag.className="new-tag";
        tag.textContent="جديدة";
        title.appendChild(tag);
      }

      const hint=document.createElement("small");
      hint.textContent="اضغطي هنا لفتح الرسالة 🎀";
      cover.append(gift,title,hint);

      const content=document.createElement("div");
      content.className="letter-content";
      content.textContent=data.text || "رسالة فارغة";

      const actions=document.createElement("div");
      actions.className="letter-actions";

      const fav=document.createElement("button");
      fav.type="button";
      fav.textContent=isFavorite?"⭐ إزالة من المفضلة":"☆ حفظ في الذكريات";
      fav.onclick=()=>{
        const current=getSaved(FAVORITES_KEY);
        const next=current.includes(docSnap.id)
          ? current.filter(id=>id!==docSnap.id)
          : [...current,docSnap.id];
        saveSaved(FAVORITES_KEY,next);
        load(favoritesOnly);
      };

      const del=document.createElement("button");
      del.type="button";
      del.className="delete-letter";
      del.textContent="🗑️ حذف";
      del.onclick=async()=>{
        if(!confirm("هل تريدين حذف هذه الرسالة نهائيًا؟")) return;
        try{
          await deleteDoc(docSnap.ref);
          saveSaved(FAVORITES_KEY,getSaved(FAVORITES_KEY).filter(id=>id!==docSnap.id));
          saveSaved(READ_KEY,getSaved(READ_KEY).filter(id=>id!==docSnap.id));
          status("تم حذف الرسالة.");
          load(favoritesOnly);
        }catch(err){
          status("لم نتمكن من حذف الرسالة. تحققي من قواعد Firebase.");
        }
      };

      actions.append(fav,del);
      cover.onclick=()=>{
        const opening=!card.classList.contains("open");
        card.classList.toggle("open");
        hint.textContent=opening?"اضغطي لإغلاق الرسالة 💗":"اضغطي هنا لفتح الرسالة 🎀";
        if(opening){
          const current=getSaved(READ_KEY);
          if(!current.includes(docSnap.id)){
            current.push(docSnap.id);
            saveSaved(READ_KEY,current);
            title.querySelector(".new-tag")?.remove();
            $("inboxStats").textContent =
              "📩 إجمالي الرسائل: "+snap.size+
              " | 🆕 الجديدة: "+Math.max(0,unread-1)+
              " | ⭐ المفضلة: "+favorites.length;
          }
          celebrate();
        }
      };

      card.append(cover,content,actions);
      $("messages").appendChild(card);
    });

    if(favoritesOnly && shown===0){
      $("messages").textContent="ما عندك رسائل محفوظة للحين ⭐";
    }
    status(snap.empty?"ما وصلتك رسائل للحين 💗":
      (favoritesOnly?"هذه رسائلك المفضلة ⭐":"عندك "+snap.size+" رسالة 🎀"));
  }catch(err){
    console.error(err);
    status("تعذر تحميل الرسائل. تحققي من الاتصال.");
  }
}
'''

pattern = r'async function load\(\)\s*\{.*?\n\}\n\n\$\("openLogin"\)'
match = re.search(pattern, s, flags=re.S)
if not match:
    raise SystemExit("لم أستطع تحديد دالة load القديمة. لم يتم حفظ التعديل.")
s = re.sub(pattern, new_load + '\n$("openLogin")', s, count=1, flags=re.S)

# 7) إضافة المفاجأة والموسيقى والوضع الليلي
extra_js = r'''
// مفاجأة يومية تتغير حسب التاريخ
const dailyMessages=[
  "أنتِ وردة تجعلين الأيام أجمل 🌷",
  "تذكري أنك تستحقين كل الأشياء الجميلة 💗",
  "ابتسمي، هناك أشياء حلوة تنتظرك 🎀",
  "وجودك يضيف لونًا جميلًا للعالم 🩷",
  "اليوم فرصة جديدة للفرح والضحك ✨",
  "أرسلي لنفسك حبًا مثلما ترسلينه للآخرين 💌",
  "أنتِ بطلة قصتك الجميلة 👑"
];
function updateDaily(){
  const day=Math.floor(Date.now()/86400000);
  $("dailyText").textContent=dailyMessages[day%dailyMessages.length];
}
$("dailyButton").onclick=()=>{
  updateDaily();
  celebrate();
  $("dailyText").textContent += " 💝";
};
updateDaily();

// الوضع الليلي
const THEME_KEY="mimi_theme_v2";
function setTheme(dark){
  document.body.classList.toggle("dark",dark);
  $("themeToggle").textContent=dark?"☀️ الوضع النهاري":"🌙 الوضع الليلي";
  localStorage.setItem(THEME_KEY,dark?"dark":"light");
}
setTheme(localStorage.getItem(THEME_KEY)==="dark");
$("themeToggle").onclick=()=>{
  setTheme(!document.body.classList.contains("dark"));
};

// موسيقى هادئة أصلية مولدة داخل المتصفح
let audioContext=null;
let musicTimer=null;
let musicOn=false;
let noteIndex=0;
const notes=[523.25,659.25,783.99,659.25,587.33,698.46,783.99,698.46];

function playSoftNote(){
  if(!musicOn || !audioContext) return;
  const osc=audioContext.createOscillator();
  const gain=audioContext.createGain();
  const now=audioContext.currentTime;
  osc.type="sine";
  osc.frequency.value=notes[noteIndex%notes.length];
  gain.gain.setValueAtTime(0.0001,now);
  gain.gain.exponentialRampToValueAtTime(0.045,now+0.12);
  gain.gain.exponentialRampToValueAtTime(0.0001,now+1.35);
  osc.connect(gain);
  gain.connect(audioContext.destination);
  osc.start(now);
  osc.stop(now+1.4);
  noteIndex++;
  musicTimer=setTimeout(playSoftNote,1550);
}
$("musicToggle").onclick=async()=>{
  if(!musicOn){
    const AudioCtx=window.AudioContext||window.webkitAudioContext;
    if(!AudioCtx){
      status("المتصفح لا يدعم تشغيل الموسيقى.");
      return;
    }
    audioContext=audioContext||new AudioCtx();
    if(audioContext.state==="suspended") await audioContext.resume();
    musicOn=true;
    $("musicToggle").textContent="⏸️ إيقاف الموسيقى";
    playSoftNote();
  }else{
    musicOn=false;
    clearTimeout(musicTimer);
    if(audioContext) await audioContext.suspend();
    $("musicToggle").textContent="🎵 تشغيل الموسيقى";
  }
};

$("showAll").onclick=()=>load(false);
$("showFavorites").onclick=()=>load(true);
'''

anchor = '$("openLogin").onclick=()=>show("login");'
if anchor not in s:
    raise SystemExit("لم أجد مكان إضافة وظائف الأزرار.")
if "MIMI V2 DAILY AND MUSIC" not in s:
    s = s.replace(anchor, "// MIMI V2 DAILY AND MUSIC\n" + extra_js + "\n" + anchor, 1)

# 8) حفظ الملف
p.write_text(s, encoding="utf-8")
print("تم تحديث MIMI V2 بنجاح 🎀")
print("تم الاحتفاظ بنسخة index-before-v2.html")
