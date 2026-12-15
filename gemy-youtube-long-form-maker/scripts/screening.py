"""Local editorial review player and subtitle triage. No internet, external libraries or account."""
import json
import re
import unicodedata

def inspect(plan):
    flags=[]
    for i,(a,b,text) in enumerate(plan.get("captions",[]),1):
        lines=text.strip().splitlines()
        count=sum(1 for c in text if unicodedata.category(c)[0] not in "MC")
        cps=round(count/(b-a),1)
        reasons=[]
        if len(lines)>2:
            reasons.append("أكثر من سطرين")
        if b-a<.75:
            reasons.append("مدة قصيرة")
        if cps>20:
            reasons.append("قراءة سريعة محتملة")
        if re.search(r"[\u0600-\u06ff]",text) and re.search("[a-zA-Z0-9]",text):
            reasons.append("راجع ترتيب العربي والأرقام أو الإنجليزي")
        if "<" in text or ">" in text:
            reasons.append("راجع عرض الرموز والكود في المشغّل")
        if reasons:
            flags.append(dict(cue=i,at=a,end=b,approx_chars_per_second=cps,reasons=reasons))
    return flags

def make(plan,out,save,video=False):
    flags=inspect(plan)
    save(out/"caption-review.json",dict(heuristic=True,caption_count=len(plan.get("captions",[])),review=flags))
    if not video:
        return
    marks=[]
    def add(t,kind,label):
        marks.append([t,kind,str(label)])
    for i,s in enumerate(plan["shots"],1):
        add(s["start"],"لقطات",str(i)+" · "+str(s.get("role") or s.get("cue") or s.get("camera") or s["kind"]))
        for effect in s.get("focus",[]):
            add(effect["start"],"صورة",effect.get("style","box"))
            add(effect["end"],"صورة","نهاية التركيز")
        if "pip" in s:
            add(s["start"],"صورة","المقدّم · "+s["pip"]["camera"])
    for t,title in plan.get("chapters",[]):
        add(t,"فصول",title)
    for e in plan.get("sfx",[]):
        add(e["at"],"صوت",e.get("purpose") or e["type"])
    for row in flags:
        add(row["at"],"ترجمة",str(row["cue"])+" · "+" / ".join(row["reasons"]))
    data=json.dumps(dict(marks=sorted(marks),captions=plan.get("captions",[]),fps=str(plan.get("fps",30))),
                    ensure_ascii=False,allow_nan=False).replace("<","\\u003c").replace("&","\\u0026")
    (out/"screening.html").write_text(PAGE.replace("__DATA__",data),encoding="utf-8")

PAGE="""<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none';media-src 'self' file:;style-src 'unsafe-inline';script-src 'unsafe-inline'">
<title>Gemy · مراجعة المونتاج</title>
<style>
*{box-sizing:border-box}body{background:#181a16;color:#f4ecd8;font:16px/1.7 Tahoma,Arial,sans-serif;margin:0}
main{max-width:1480px;margin:auto;padding:3vw}header,.controls{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
header{justify-content:space-between;margin-bottom:20px}h1{font-size:24px;margin:0}strong,small,time{color:#ffc85a}
.layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(290px,28%);gap:22px;direction:ltr}
section,aside{direction:rtl}video{background:#090a09;width:100%;border-radius:12px;display:block;max-height:69vh}
button,select,input{font:inherit;background:#292d25;color:inherit;border:1px solid #484e40;border-radius:8px;padding:7px 12px}
button{cursor:pointer}button:hover,button:focus,button.active{border-color:#ffc85a;background:#404827}
nav{overflow:auto;max-height:67vh;display:grid;gap:7px;padding:6px 0}nav button{text-align:right;width:100%;overflow-wrap:anywhere}
time{float:left;font:14px/1.8 Consolas,monospace;direction:ltr;margin-right:7px}.controls{margin:12px 0}
small{font-size:14px}#clock{font:16px Consolas,monospace}p{color:#c5c9ba;font-size:14px}
#find{min-width:0;width:100%;margin-top:6px}#kind{width:100%}#cue{white-space:pre-line;font-size:19px;overflow-wrap:anywhere}
@media(max-width:880px){.layout{display:block}nav{max-height:45vh}}
</style><main><header><h1><strong>Gemy</strong> · مراجعة المونتاج</h1><div dir="ltr" id="clock">00:00.000</div></header>
<div class="layout"><section><video id="film" src="film.mp4" controls playsinline preload="metadata"></video>
<div class="controls"><button id="prev">الفريم السابق</button><button id="next">الفريم التالي</button>
<button id="subs">إخفاء الترجمة</button><button id="quiet">كتم الصوت</button></div>
<div id="cue" dir="auto"></div>
<p>اختار علامة عشان تراجع توقيتها. راجع وضوح الكلام، ومكان الترجمة، والعودة للكاميرا. العلامات اقتراحات للمراجعة. تأكّد من الفريم الدقيق في الصور المفكوكة.</p></section>
<aside><select aria-label="نوع العلامة" id="kind"><option value="">كل العلامات</option></select>
<input id="find" type="search" aria-label="بحث" placeholder="ابحث في الكلمات والعلامات"><nav id="marks"></nav></aside></div></main>
<script>
const data=__DATA__, el=id=>document.getElementById(id),v=el('film'), track=v.addTextTrack('subtitles','Gemy');
const [n,d=1]=data.fps.split('/').map(Number), step=d/n;
function stamp(t){return new Date(Math.round(t*1000)).toISOString().slice(11,23)}
track.mode='showing';
for(const [a,b,text] of data.captions){
  const c=new VTTCue(a,b,text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;'));
  track.addCue(c);
}
function refresh(){
 el('clock').textContent=stamp(v.currentTime);
 const active=data.captions.find(c=>c[0]<=v.currentTime && v.currentTime<c[1]);
 el('cue').textContent=active && track.mode==='showing' ? active[2] : '';
}
for(const tag of new Set(data.marks.map(m=>m[1])))el('kind').add(new Option(tag,tag));
function seek(t){v.pause();v.currentTime=Math.max(0,Math.min(t,Math.max(0,(v.duration||t+step)-.001)))}
function fill(){
 const query=el('find').value.trim().toLowerCase(),kind=el('kind').value;
 const rows=[...data.marks];
 if(query && (!kind || kind==='ترجمة'))for(const [a,b,t] of data.captions)rows.push([a,'ترجمة',t]);
 const list=el('marks');list.replaceChildren();
 for(const [at,tag,text] of rows.sort((a,b)=>a[0]-b[0])){
   if((kind&&tag!==kind)||!(tag+' '+text).toLowerCase().includes(query))continue;
   const btn=document.createElement('button'),time=document.createElement('time'),label=document.createElement('small');
   time.textContent=stamp(at);label.textContent=tag;
   btn.append(time,label,document.createElement('br'),document.createTextNode(text));
   btn.onclick=()=>{list.querySelector('.active')?.classList.remove('active');btn.classList.add('active');seek(at)};
   list.append(btn);
 }
 if(!list.children.length)list.textContent='مفيش نتائج مطابقة';
}
el('find').oninput=fill;el('kind').onchange=fill;
el('prev').onclick=()=>seek(v.currentTime-step);el('next').onclick=()=>seek(v.currentTime+step);
el('quiet').onclick=()=>{v.muted=!v.muted};v.onvolumechange=()=>el('quiet').textContent=v.muted?'تشغيل الصوت':'كتم الصوت';
el('subs').onclick=()=>{track.mode=track.mode==='showing'?'hidden':'showing';el('subs').textContent=track.mode==='showing'?'إخفاء الترجمة':'إظهار الترجمة';refresh()};
v.ontimeupdate=v.onseeked=refresh;fill();
</script></html>"""
