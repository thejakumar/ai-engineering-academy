from pathlib import Path
p=Path('/mnt/data/ai-learning-academy')
f=p/'index.html'; s=f.read_text()
s=s.replace('<title>AI Engineering Academy | My Learning Journey</title>','<title>AI Engineering Academy | 3 Learning Paths</title>')
s=s.replace('<button class="nav" data-view="library">▦ &nbsp; Lesson Library</button>', '<button class="nav" data-view="course">▦ &nbsp; 3 Learning Tracks</button>')
s=s.replace('<button class="nav" data-view="library">Library</button>', '<button class="nav" data-view="course">Courses</button>')
s=s.replace('<button class="nav" data-view="lesson">▣ &nbsp; Day 1 — Full Lesson</button>','<button class="nav" data-view="lesson">▣ &nbsp; Interactive Day 1</button>')
s=s.replace('<button class="nav" data-view="progress">✓ &nbsp; My Progress</button>','<button class="nav" data-view="course">✓ &nbsp; All Lesson Progress</button>')
s=s.replace('<button class="nav" data-view="library">', '<button class="nav" data-view="course">')
s=s.replace('Only Day 1 currently contains complete lesson content. Future days are organized as curriculum placeholders, ready to be populated as you learn.','All 365 daily study guides are populated, with practical exercises and 52 module-level code labs. Day 1 additionally includes a deeper interactive lesson.')
s=s.replace('A practical 365-day journey', 'Choose a 90-day, 180-day or 365-day journey')
s=s.replace('data-go="roadmap">Explore roadmap','data-go="course">Choose my course')
# Original JS is still responsible for the fully interactive Day1, progress backup and theme.
insert='''
<section class="view" id="course">
 <div class="eyebrow">Choose your pace</div>
 <h1>One academy. Three pathways.</h1>
 <p class="lede">Every track covers the entire AI engineering landscape, at a different depth. Switch anytime: completed lesson IDs and notes are preserved across tracks.</p>
 <div class="trackgrid" id="trackCards"></div>
 <div class="card"><div class="row"><div><h2 id="trackTitle">Your daily curriculum</h2><div class="muted" id="trackSub"></div></div><span class="pill" id="trackStat"></span></div>
 <div class="bar"><span id="trackBar"></span></div>
 <div class="row" style="margin-top:18px"><input class="search" id="courseSearch" placeholder="Search topics, units and concepts…" aria-label="Search lessons"><select id="unitFilter" aria-label="Filter by weekly module"><option value="">All modules</option></select></div>
 <p class="minor">Select a day for an explanation, a real-world scenario, a visual workflow, a starter coding lab, an applied challenge and a knowledge check.</p>
 <div class="lesson-list" id="courseDays"></div></div>
</section>
<section class="view" id="study">
 <div class="row"><button class="btn secondary small" id="backToCourse">← Courses</button><span class="pill" id="studyBadge"></span></div>
 <h1 id="studyTitle"></h1><p class="lede" id="studyObjective"></p>
 <div class="card"><span class="eyebrow">Concept explained</span><h2>What you're learning</h2><p id="studyConcept"></p><div class="art" id="studyVisual"></div><p id="studyIntuition"></p></div>
 <div class="card"><span class="eyebrow">Industry application</span><h2>Use it at work</h2><p id="studyScenario"></p><h3>Today's implementation task</h3><p id="studyExercise"></p></div>
 <div class="card"><span class="eyebrow">Hands-on lab</span><h2>Code and experiment</h2><p id="studyCodeNote"></p><pre><code id="studyCode"></code></pre><button class="btn secondary small" id="studyCopy">Copy starter code</button><p class="minor">Run Python locally. Labs span one module and should be adapted for the specific daily topic; this page does not execute code.</p></div>
 <div class="card"><span class="eyebrow">Retention and mastery</span><h2>Knowledge check</h2><div id="studyQuestion"></div><div id="studyFeedback" class="feedback" hidden></div><button class="btn small" id="studyGrade">Check answer</button><h3 style="margin-top:22px">Your notes / solution</h3><textarea id="studyNotes" style="width:100%;min-height:135px;border:1px solid var(--border);border-radius:10px;padding:14px;background:var(--surface);color:var(--text);font:inherit" placeholder="Write your approach, snippets, tradeoffs, mistakes and takeaways. Notes are saved in this browser."></textarea><p class="minor" id="studyCheckpoint"></p></div>
 <div class="card"><h2>Module project</h2><p id="studyProject"></p><div class="row"><button class="btn" id="studyComplete">Mark complete</button><button class="btn secondary" id="studyNext">Next lesson →</button></div></div>
</section>
'''
s=s.replace('<section class="view" id="progress">', insert+'<section class="view" id="progress">')
# curriculum before existing code starts (not needed by old script but available for addon).
s=s.replace('<script>\nconst KEY=', '<script src="curriculum.js"></script>\n<script>\nconst KEY=')
css='''
<style>
.trackgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:25px 0}.trackcard{border:2px solid var(--border);padding:22px;border-radius:16px;background:var(--surface);text-align:left;color:var(--text);min-height:200px}.trackcard.isselected{border-color:var(--primary);background:var(--soft)}.trackcard h2{font-size:22px}.trackcard .big{font-size:38px;font-weight:800;line-height:1.1}.trackcard p{font-size:13px;color:var(--muted)}.day.unit{font-weight:600}.day.completed{border-left:4px solid var(--good)}.day .minor{margin-top:8px}.study-flow{display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;padding:17px}.flowbox{padding:13px 17px;border:1px solid var(--primary);border-radius:10px;background:var(--soft);font-size:12px;max-width:195px;text-align:center}.flowarrow{font-size:20px;color:var(--muted)}#studyQuestion label{display:block;border:1px solid var(--border);padding:11px;margin:7px 0;border-radius:9px;cursor:pointer}#studyQuestion label:has(input:checked){background:var(--soft);border-color:var(--primary)}@media(max-width:1000px){.trackgrid{grid-template-columns:1fr}}@media(max-width:750px){.trackgrid{grid-template-columns:1fr}}
</style>
'''
s=s.replace('</head>',css+'</head>')
addon=r'''
<script>
(function(){
const D=window.ACADEMY_DATA; if(!D){alert('curriculum.js is missing. Keep the files together.');return;}
const get=id=>document.getElementById(id);
const escape=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KEY2='ai-academy-courses-v2';
let prog;try{prog=JSON.parse(localStorage.getItem(KEY2)||'{}')}catch{prog={}};
prog={mode:'365',completed:[],notes:{},...prog};
if(!['90','180','365'].includes(prog.mode))prog.mode='365';
const save2=()=>{try{localStorage.setItem(KEY2,JSON.stringify(prog))}catch(e){alert('Could not save progress in this browser. Export a backup.')}};
const trackMeta={
 '90':{title:'90-Day Crash Course',blurb:'Fast exposure to every major AI engineering domain. 1–2 carefully prioritized days per module.',pace:'~90–120 min/day',tag:'Fastest path'},
 '180':{title:'180-Day Career Builder',blurb:'Broad fundamentals plus additional implementation, testing, comparisons and projects.',pace:'~60–90 min/day',tag:'Balanced'},
 '365':{title:'365-Day Deep Dive',blurb:'All 365 study guides across 52 modules, including advanced security, platform and research topics.',pace:'~45–75 min/day',tag:'Most thorough'}
};
const completed=()=>new Set([...(prog.completed||[]),...((JSON.parse(localStorage.getItem('ai-academy-progress-v1')||'{}').done)||[])]);
let activeDay=1;
function openSection(v){document.querySelectorAll('.view').forEach(x=>x.classList.toggle('active',x.id===v));document.querySelectorAll('.nav').forEach(x=>x.classList.toggle('active',x.dataset.view===v));window.scrollTo(0,0);history.replaceState(null,'','#'+v)}
function drawTracks(){
 const allDone=completed();let h='';
 for(const [n,m] of Object.entries(trackMeta)){const list=D.tracks[n];const count=list.filter(d=>allDone.has(d)).length;
 h+=`<button class="trackcard ${prog.mode===n?'isselected':''}" data-mode="${n}" aria-pressed="${prog.mode===n}"><span class="pill">${escape(m.tag)}</span><div class="big" style="margin-top:12px">${n} days</div><h2>${escape(m.title)}</h2><p>${escape(m.blurb)}</p><small>${escape(m.pace)} · ${count}/${n} completed</small></button>`}
 get('trackCards').innerHTML=h; document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{prog.mode=b.dataset.mode;save2();drawTracks();drawDays()});
}
function drawDays(){
 const days=D.tracks[prog.mode],needle=get('courseSearch').value.toLowerCase(),unit=get('unitFilter').value,done=completed();
 let hits=days.map((day,i)=>({...D.lessons[day-1],session:i+1})).filter(x=>(!unit||x.unit===unit)&&(`${x.title} ${x.unit} ${x.goal} ${x.scenario}`.toLowerCase().includes(needle)));
 get('courseDays').innerHTML=hits.map(l=>`<button class="day ${done.has(l.day)?'completed':'available'}" data-study="${l.day}"><b>Day ${l.session} ${done.has(l.day)?'✓':''}</b><span>${escape(l.title)}</span><span class="minor">Week ${l.week} · ${escape(l.unit)}</span></button>`).join('')||'<p>No matching lessons. Clear the filters.</p>';
 document.querySelectorAll('[data-study]').forEach(b=>b.onclick=()=>openStudy(+b.dataset.study));
 const count=days.filter(d=>done.has(d)).length;
 get('trackTitle').textContent=trackMeta[prog.mode].title;
 get('trackSub').textContent=trackMeta[prog.mode].pace+' · '+D.weeks.length+' topic modules';
 get('trackStat').textContent=count+' / '+days.length+' completed';get('trackBar').style.width=(count/days.length*100)+'%';
}
const selectedDays=()=>D.tracks[prog.mode];
function openStudy(day){
 activeDay=day;
 if(day===1){openSection('lesson');return;}
 const l=D.lessons[day-1],pos=selectedDays().indexOf(day)+1;
 get('studyBadge').textContent=`${trackMeta[prog.mode].title} · Session ${pos} / ${selectedDays().length}`;
 get('studyTitle').textContent=l.title;get('studyObjective').textContent=l.goal;
 get('studyConcept').textContent=l.concept;
 get('studyIntuition').textContent=l.intuition;
 get('studyVisual').innerHTML=`<div class="study-flow"><div class="flowbox"><b>Input</b><br>${escape(l.scenario)}</div><div class="flowarrow">→</div><div class="flowbox"><b>Technique</b><br>${escape(l.title)}</div><div class="flowarrow">→</div><div class="flowbox"><b>Verify</b><br>Metrics + edge cases</div></div>`;
 get('studyScenario').textContent=`Imagine ${l.scenario.charAt(0).toLowerCase()+l.scenario.slice(1)}. Choose inputs and evaluate whether today's method actually improves the workflow.`;
 get('studyExercise').textContent=l.exercise;
 get('studyCode').textContent=l.code;
 get('studyCodeNote').textContent=l.codeNote;
 get('studyCheckpoint').textContent='Completion checkpoint: '+l.checkpoint;
 get('studyProject').textContent=l.project;
 get('studyNotes').value=prog.notes[day]||'';
 get('studyQuestion').innerHTML=`<h3>${escape(l.question)}</h3>`+l.choices.map((a,i)=>`<label><input type="radio" name="lessonCheck" value="${i}"> ${escape(a)}</label>`).join('');
 get('studyFeedback').hidden=true;get('studyGrade').disabled=false;
 get('studyComplete').textContent=completed().has(day)?'✓ Completed · Undo':'Mark complete';
 get('studyNext').disabled=pos===selectedDays().length;
 openSection('study');
}
get('studyGrade').onclick=()=>{const chosen=document.querySelector('input[name="lessonCheck"]:checked');if(!chosen){alert('Choose an answer first.');return}const l=D.lessons[activeDay-1];get('studyFeedback').hidden=false;get('studyFeedback').textContent=(+chosen.value===l.answer?'Correct. ':'Review this. ')+l.explanation};
get('studyNotes').oninput=e=>{prog.notes[activeDay]=e.target.value;save2()};
get('studyCopy').onclick=()=>navigator.clipboard.writeText(D.lessons[activeDay-1].code).then(()=>alert('Starter code copied')).catch(()=>alert('Select and copy the code manually'));
get('studyComplete').onclick=()=>{let c=new Set(prog.completed);c.has(activeDay)?c.delete(activeDay):c.add(activeDay);prog.completed=[...c];save2();drawTracks();drawDays();get('studyComplete').textContent=completed().has(activeDay)?'✓ Completed · Undo':'Mark complete'};
get('studyNext').onclick=()=>{const a=selectedDays();let i=a.indexOf(activeDay);if(i>=0&&i+1<a.length)openStudy(a[i+1])};
get('backToCourse').onclick=()=>{drawTracks();drawDays();openSection('course')};
get('courseSearch').oninput=drawDays;get('unitFilter').onchange=drawDays;
get('unitFilter').innerHTML='<option value="">All modules</option>'+D.weeks.map(w=>`<option value="${escape(w.name)}">${escape(w.name)}</option>`).join('');
// Override library affordance and provide a deep link to the full Day 1 experience.
for(const e of document.querySelectorAll('button'))if(e.dataset.go==='library')e.dataset.go='course';
const oldExport=get('export');oldExport.addEventListener('click',()=>{
 const data={app:'AI Engineering Academy - Three Tracks',version:2,courses:prog,day1:JSON.parse(localStorage.getItem('ai-academy-progress-v1')||'{}')};
 const a=document.createElement('a'),u=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));a.href=u;a.download='ai-academy-all-tracks.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);
});
// Upgrade backup import to restore new track records when importing a v2 file.
get('import').addEventListener('change',async e=>{const file=e.target.files?.[0];if(!file)return;try{const x=JSON.parse(await file.text());if(x.app==='AI Engineering Academy - Three Tracks'&&x.version===2&&x.courses){prog={mode:'365',completed:[],notes:{},...x.courses};save2();drawTracks();drawDays();alert('Course track progress restored. Day 1 legacy backup can be restored separately.')}}catch{}},true);
get('erase').addEventListener('click',()=>{if(confirm('Also clear all three course track records and notes?')){prog={mode:'365',completed:[],notes:{}};save2();drawTracks();drawDays()}},true);
drawTracks();drawDays();
if(['course','study'].includes(location.hash.slice(1)))openSection('course');
// New users discover tracks first instead of a stale placeholder library.
if(!localStorage.getItem('ai-academy-first-visit-v2')){localStorage.setItem('ai-academy-first-visit-v2','1');openSection('course')}
})();
</script>
'''
s=s.replace('</body></html>',addon+'</body></html>')
f.write_text(s)
print('index size',f.stat().st_size)
