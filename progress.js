(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.AcademyProgress=api;})(typeof globalThis==='object'?globalThis:this,function(){
 'use strict';
 const KEY='ai-academy-v3',legacyKeys=['ai-academy-progress-v1','ai-academy-courses-v2','ai-academy-pages-v1'];
 const object=x=>x&&typeof x==='object'&&!Array.isArray(x);
 const validId=id=>typeof id==='string'&&(/^(original|chat):[1-9]\d*$/.test(id))&&+id.split(':')[1]<=(id.startsWith('chat:')?17:365);
 const blank=()=>({schemaVersion:3,mode:'365',completed:[],notes:{},checkpoints:{},quizzes:{},legacyDay1:{done:[],goals:[],best:null,notes:'',dark:false},rawLegacy:{}});
 function legacy(x){
  x=object(x)?x:{};return {done:Array.isArray(x.done)?[...new Set(x.done.filter(n=>Number.isInteger(n)&&n>=1&&n<=365))]:[],goals:Array.isArray(x.goals)?[...new Set(x.goals.filter(n=>Number.isInteger(n)&&n>=0&&n<5))]:[],best:Number.isInteger(x.best)&&x.best>=0&&x.best<=5?x.best:null,notes:typeof x.notes==='string'?x.notes:'',dark:x.dark===true};
 }
 function clean(x){
  if(!object(x)||x.schemaVersion!==3)throw Error('This is not a version 3 progress record.');
  for(const key of ['completed'])if(!Array.isArray(x[key]))throw Error('Invalid '+key+' list.');
  for(const key of ['notes','checkpoints','quizzes'])if(x[key]!==undefined&&!object(x[key]))throw Error('Invalid '+key+' record.');
  const out=blank();out.mode=['90','180','365'].includes(x.mode)?x.mode:'365';
  out.completed=[...new Set(x.completed.filter(validId))];
  out.notes=Object.fromEntries(Object.entries(x.notes||{}).filter(([id,v])=>validId(id)&&typeof v==='string'&&v.length<=100000));
  out.checkpoints=Object.fromEntries(Object.entries(x.checkpoints||{}).filter(([id,v])=>validId(id)&&Array.isArray(v)).map(([id,v])=>[id,[...new Set(v.filter(n=>Number.isInteger(n)&&n>=0&&n<(id==='chat:16'?7:4)))]]));
  out.quizzes=Object.fromEntries(Object.entries(x.quizzes||{}).filter(([id,v])=>validId(id)&&object(v)).map(([id,v])=>[id,{best:Number.isInteger(v.best)&&v.best>=0&&v.best<=3?v.best:0,last:Number.isInteger(v.last)&&v.last>=0&&v.last<=3?v.last:0,answers:Array.isArray(v.answers)?v.answers.slice(0,3).map(a=>Number.isInteger(a)&&a>=0&&a<4?a:null):[]} ]));
  out.legacyDay1=legacy(x.legacyDay1);
  out.rawLegacy=object(x.rawLegacy)?Object.fromEntries(Object.entries(x.rawLegacy).filter(([k,v])=>(legacyKeys.includes(k)||k===KEY)&&typeof v==='string')):{};
  return out;
 }
 function migrate(records){
  const out=blank(),report=[];
  for(const key of legacyKeys){
   const raw=records[key];if(!raw)continue;out.rawLegacy[key]=raw;
   let x;try{x=JSON.parse(raw)}catch{report.push(key+': unreadable JSON retained in backup.');continue;}
   if(!object(x)){report.push(key+': invalid record retained in backup.');continue;}
   if(key==='ai-academy-progress-v1'){
    out.legacyDay1=legacy(x);out.completed.push(...out.legacyDay1.done.map(n=>'original:'+n));
    report.push('Original Day 1 data and original lesson completion IDs preserved.');
   }else if(key==='ai-academy-courses-v2'){
    if(['90','180','365'].includes(x.mode))out.mode=x.mode;
    if(Array.isArray(x.completed))out.completed.push(...x.completed.filter(n=>Number.isInteger(n)&&n>=1&&n<=365).map(n=>'original:'+n));
    if(object(x.notes))for(const [n,v]of Object.entries(x.notes))if(validId('original:'+n)&&typeof v==='string')out.notes['original:'+n]=v;
    report.push('Three-track completion and notes mapped by unchanged original lesson IDs.');
   }else{
    if(['90','180','365'].includes(x.track))out.mode=x.track;
    if(Array.isArray(x.done))out.completed.push(...x.done.filter(n=>Number.isInteger(n)&&n>=1&&n<=17).map(n=>'chat:'+n));
    if(object(x.notes))for(const[n,v]of Object.entries(x.notes))if(validId('chat:'+n)&&typeof v==='string')out.notes['chat:'+n]=v;
    report.push('Reader Days 1–17 mapped to companion lessons; original track days were not inferred.');
   }
  }
  return {progress:clean(out),report};
 }
 function parseBackup(x){
  if(!object(x))throw Error('Backup must be a JSON object.');
  if(x.app==='AI Engineering Academy'&&x.version===3)return {progress:clean(x.progress),report:['Version 3 full backup.']};
  if(x.app==='AI Engineering Academy - Three Tracks'&&x.version===2&&object(x.courses)&&Array.isArray(x.courses.completed))return migrate({'ai-academy-courses-v2':JSON.stringify(x.courses),'ai-academy-progress-v1':JSON.stringify(legacy(x.day1))});
  if(x.app==='AI Engineering Academy'&&x.version===1&&object(x.progress)&&Array.isArray(x.progress.done))return migrate({'ai-academy-progress-v1':JSON.stringify(x.progress)});
  if(x.app==='AI Engineering Academy'&&Array.isArray(x.done)&&object(x.notes))return migrate({'ai-academy-pages-v1':JSON.stringify(x)});
  throw Error('Unrecognized backup format. Use an Academy export, not a curriculum file.');
 }
 function merge(current,incoming){
  const a=clean(current),b=clean(incoming);
  for(const[id,text]of Object.entries(b.notes))if(a.notes[id]&&a.notes[id]!==text)b.notes[id]=a.notes[id]+'\n\n--- Imported note ---\n'+text;
  return clean({...a,...b,completed:[...new Set([...a.completed,...b.completed])],notes:{...a.notes,...b.notes},checkpoints:Object.fromEntries([...new Set([...Object.keys(a.checkpoints),...Object.keys(b.checkpoints)])].map(id=>[id,[...new Set([...(a.checkpoints[id]||[]),...(b.checkpoints[id]||[])])]])),quizzes:{...a.quizzes,...Object.fromEntries(Object.entries(b.quizzes).map(([id,q])=>[id,{...q,best:Math.max(a.quizzes[id]?.best||0,q.best)}]))},legacyDay1:{...a.legacyDay1,...b.legacyDay1,goals:[...new Set([...a.legacyDay1.goals,...b.legacyDay1.goals])],done:[...new Set([...a.legacyDay1.done,...b.legacyDay1.done])],best:a.legacyDay1.best===null?b.legacyDay1.best:b.legacyDay1.best===null?a.legacyDay1.best:Math.max(a.legacyDay1.best,b.legacyDay1.best),notes:a.legacyDay1.notes===b.legacyDay1.notes?a.legacyDay1.notes:[a.legacyDay1.notes,b.legacyDay1.notes].filter(Boolean).join('\n\n--- Imported reflection ---\n')},rawLegacy:{...a.rawLegacy,...b.rawLegacy}});
 }
 function load(storage){
  const report=[],records={};let raw;
  try{raw=storage.getItem(KEY)}catch{return {progress:blank(),report:['Browser storage is unavailable. Changes stay in this tab; export a backup.']};}
  if(raw){try{return {progress:clean(JSON.parse(raw)),report}}catch{report.push('Version 3 storage is invalid. It was left untouched; export available data before replacing it.');}}
  for(const key of legacyKeys)try{records[key]=storage.getItem(key)}catch{report.push('Could not read '+key);}
  const migrated=migrate(records);if(raw)migrated.progress.rawLegacy[KEY]=raw;return {progress:migrated.progress,report:[...report,...migrated.report]};
 }
 function save(storage,progress){storage.setItem(KEY,JSON.stringify(clean(progress)));}
 return {KEY,legacyKeys,blank,legacy,validId,clean,migrate,parseBackup,merge,load,save};
});
