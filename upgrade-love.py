
from pathlib import Path

p = Path("index.html")
s = p.read_text()

marker = '<section id="visitor">'
if 'id="loveWelcome"' in s:
    print("رسالة الحب موجودة بالفعل.")
    raise SystemExit

love = '''
  <section id="loveWelcome" hidden>
    <div class="love-envelope">
      <div style="font-size:65px">💌</div>
      <h2>رسالة خاصة من عبودي</h2>
      <p>فيه شخص يحب يقول لك شيئًا يا ميمي 🎀</p>
      <button type="button" id="openLoveLetter">افتحي رسالتك يا ميمي 💗</button>
      <div id="loveLetter" hidden class="love-letter">
        <div style="font-size:38px">💗🌷🎀</div>
        <h2>إلى ميمي، ملكتي الجميلة</h2>
        <p>
          يا أجمل صدفة في حياتي،
          حبيت أترك لك هنا رسالة صغيرة تذكرك دائمًا
          إنك شخص مميز وغالي عندي.

          أتمنى أشوفك سعيدة دائمًا،
          وتكون أيامك مليانة فرح وابتسامات.
          مهما كانت المسافات أو الأيام،
          مكانتك عندي لها معنى خاص.

          أحبك يا ميمي، وابتسمي دائمًا.
        </p>
        <h2>من عبودي ❤️</h2>
      </div>
    </div>
  </section>
'''

s = s.replace(marker, love + '\n  ' + marker, 1)

css = '''
.love-envelope{
  margin:18px 0;
  padding:22px 15px;
  border:2px solid white;
  border-radius:27px;
  background:linear-gradient(145deg,#fff0f7,#f4eaff,#eaf8ff);
  box-shadow:0 10px 28px #d99bc833;
}
.love-letter{
  margin-top:16px;
  padding:20px 15px;
  border-radius:20px;
  background:#fff;
  border:1px dashed #e9afd0;
  animation:letterOpen .5s ease;
}
.love-letter p{
  white-space:pre-line;
  line-height:2.1;
  color:#986b91;
}
body.dark .love-envelope,
body.dark .love-letter{
  background:#44334e;
  color:#ffe1f1;
}
body.dark .love-letter p{color:#ffe1f1}
'''

s = s.replace('</style>', css + '\n</style>', 1)

js = '''
// رسالة عبودي الخاصة بميمي
const loveSeenKey = "mimi_love_letter_seen_v1";

function showLoveWelcome(){
  if(sessionStorage.getItem(loveSeenKey) !== "yes"){
    $("loveWelcome").hidden = false;
    $("visitor").hidden = true;
  }
}

$("openLoveLetter").onclick = () => {
  $("loveLetter").hidden = false;
  $("openLoveLetter").hidden = true;
  sessionStorage.setItem(loveSeenKey, "yes");
  celebrate();
};

'''

s = s.replace('// MIMI V2 DAILY AND MUSIC', js + '\\n// MIMI V2 DAILY AND MUSIC', 1)

s = s.replace('show("visitor");\n    if(user)', 'show("visitor");\n    showLoveWelcome();\n    if(user)', 1)

p.write_text(s)
print("تمت إضافة رسالة عبودي لميمي بنجاح 🎀")

