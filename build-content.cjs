const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=__dirname;
const original=JSON.parse(fs.readFileSync(path.join(root,'curriculum.json'),'utf8'));
const {modules}=require('./content/systems-modules.cjs');
const labs=require('./content/labs.cjs');
const day16=require('./content/day16.cjs');
if(modules.length!==52||labs.length!==52)throw Error('Expected 52 authored modules and labs');
const reader=fs.readFileSync(path.join(root,'archive/reader-v1.html'),'utf8');
const legacyLessons=vm.runInNewContext(reader.match(/const lessons=(\[.*?\]);const KEY/s)[1]);
const mappings=[[1,0],[2,0],[3,3],[6,0],[5,1],[6,1],[6,2],[7,6],[11,5],[8,5],[8,4],[10,1],[9,0],[9,1],[9,2],[4,6],[13,1]];
const urls={
 python:'https://docs.python.org/3/tutorial/',numpy:'https://numpy.org/doc/stable/user/absolute_beginners.html',
 sklearn:'https://scikit-learn.org/stable/user_guide.html',torch:'https://docs.pytorch.org/tutorials/beginner/basics/intro.html',
 mcp:'https://modelcontextprotocol.io/docs/learn/architecture',sql:'https://www.sqlite.org/windowfunctions.html'
};
fs.mkdirSync(path.join(root,'labs'),{recursive:true});
modules.forEach((m,i)=>{
 if(m.topics.length!==7||m.topics.some(t=>!t.teach||!t.task||!t.result))throw Error('Incomplete module '+(i+1));
 Object.assign(m,{week:i+1,name:original.weeks[i].name,code:labs[i],codePath:`labs/module-${String(i+1).padStart(2,'0')}.py`,
  topics:m.topics.map((t,j)=>({...t,title:original.weeks[i].topics[j]})),
  labType:i>=23?'Offline numerical or application-contract experiment':'Runnable local algorithm lab',
  references:[{title:i===34?'MCP architecture':i>=16&&i<=18?'PyTorch fundamentals':i===6?'SQLite windows':i<2||i>=23?'Python: local experiment foundations':i<4?'NumPy fundamentals':'scikit-learn guide',url:i===34?urls.mcp:i>=16&&i<=18?urls.torch:i===6?urls.sql:i<2||i>=23?urls.python:i<4?urls.numpy:urls.sklearn}]
 });
 fs.writeFileSync(path.join(root,m.codePath),`# Academy module ${i+1}: ${m.name}\n# ${m.scenario}\n${m.code}\n`);
});
const chat=legacyLessons.map((l,i)=>({id:`chat:${i+1}`,day:i+1,title:l[0],scenario:l[1],legacy:{concept:l[2],exercise:l[3],question:l[4],answer:l[5]},week:mappings[i][0],focus:mappings[i][1],provenance:i===15?'Restored from the Day 16 text supplied in this chat. The two truncated Python snippets were completed; movie scores are calculated from the provided vectors.':'Reconstructed expansion of the published reader topic. Original detailed chat text was unavailable; this is newly authored teaching material, not a verbatim restoration.'}));
chat[15].article=day16.html;
chat[15].references=[{title:'scikit-learn nearest-neighbor methods',url:'https://scikit-learn.org/stable/modules/neighbors.html'},{title:'NumPy linear algebra',url:'https://numpy.org/doc/stable/reference/routines.linalg.html'}];
chat[15].labs=[['Movie recommender','python',day16.movieCode,'labs/day16_movie_recommender.py'],['KNN digit classifier','python',day16.knnCode,'labs/day16_knn_digits.py'],['C# cosine similarity','csharp',day16.csharp,'labs/day16_cosine.cs'],['Optional local semantic file search','python',day16.searchCode,'labs/day16_local_file_search.py']].map(([title,language,code,file])=>({title,language,code,file}));
chat[15].labs.forEach(l=>fs.writeFileSync(path.join(root,l.file),l.code+'\n'));
chat[15].checkpoints=['Calculate Euclidean 5 and Manhattan 7 for (1,2) and (5,5).','Explain cosine and dot product, including the zero-vector case.','Run the movie recommender and verify the top three scores.','Run KNN digits and record held-out accuracy with a fixed split.','Compare K and scaling using validation rather than final-test tuning.','Explain exact search, HNSW and the connection to RAG.','Score 3/3 on the graded quiz.'];
chat[15].quiz=[
 {q:'A=[1,2,3] and B=[10,20,30]. What is cosine similarity?',options:['0.1','1.0','10.0','0.0'],correct:1,why:'B is a positive multiple of A, so their nonzero directions match and cosine is 1.'},
 {q:'Mileage dominates the distances in a car recommender. What should you investigate first?',options:['Adding a larger GPU','Increasing K to 1,000','Feature scaling and appropriate weighting','Replacing the algorithm with an LLM'],correct:2,why:'Measurement units can dominate raw distances; scaling and task-appropriate weights address the geometry.'},
 {q:'You store 10 million embeddings and can accept a small reduction in exact-neighbor recall to reduce latency. What is suitable?',options:['Approximate nearest-neighbor indexing such as HNSW','Retraining an LLM for every query','Increasing every vector dimension','Removing metadata and access controls'],correct:0,why:'ANN indexes trade indexing cost, memory and exact recall for query efficiency; permission filtering remains required.'}
];
const capstone={title:'Graduation: ship and review an evaluated AI system',core:'Build a small source-grounded technical assistant or a local business-analysis feature. Choose a user, a data boundary and a measurable task before choosing models. Your submission must connect the foundations, retrieval, evaluation and production modules with evidence from a running implementation. A design document alone does not satisfy the implementation requirement.',tasks:['Publish a reproducible local start command, dependency manifest and synthetic sample dataset.','Label at least 20 independent test cases, including five unsupported questions and five permission or adversarial cases.','Report task quality, P50/P95 latency and estimated cost per successful task against a simpler baseline.','Demonstrate zero cross-tenant results, bounded retries and recovery after one injected failure.','Deliver an architecture decision record, data retention plan, model card and an observed rollback or restore test.'],result:'A reproducible artifact with independent evaluation evidence and explicit unresolved limitations.'};
const data={version:3,modules,chat,capstone,source:{originalZip:'ai-engineering-academy-v2 (4).zip',sha256:'6daea78ee330093790256793496d95cabed7b35cf7b38aec6d8ddf3ecd33f9d4',day17Archive:'Unavailable in accessible attachments, Downloads and workspace searches.',missingDetailedChatDays:[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17]}};
fs.writeFileSync(path.join(root,'lesson-data.js'),'window.ACADEMY_EXPANDED='+JSON.stringify(data).replace(/</g,'\\u003c')+';\n');
fs.writeFileSync(path.join(root,'lesson-data.json'),JSON.stringify(data,null,2)+'\n');
console.log('Built 52 modules, 364 topic assignments, graduation capstone and 17 companion lessons.');
