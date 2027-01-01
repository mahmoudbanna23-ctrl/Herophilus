// Build-time only: evaluate copied presentation functions in an isolated specimen context.
const fs=require('fs'),vm=require('vm'),path=require('path');
const root=__dirname;
const NOW=Date.UTC(2027,0,1,10,0,0);
class SpecimenDate extends Date {constructor(...args){super(...(args.length?args:[NOW]));}static now(){return NOW;}}
const data=JSON.parse(fs.readFileSync(path.join(root,'../exam/ref/sample-data.json'),'utf8'));
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const dummy=()=>({classList:{add(){},remove(){}},focus(){},setSelectionRange(){},addEventListener(){},dataset:{}});
const c={console,Date:SpecimenDate,JSON,Math,Set,Array,String,Number,Object,esc,ico:()=>'',md:s=>'<p>'+esc(s)+'</p>',mdInline:esc,
 setTimeout:()=>0,clearTimeout(){},$:dummy,document:{getElementById:()=>null,querySelector:()=>null},location:{protocol:'https:'},navigator:{userAgent:''},
 profiles:[{id:'a',name:'Nour',av:{v:'athena'},pin:'1234'},{id:'b',name:'Omar',av:{v:'asclepius'}},{id:'c',name:'Salma',av:{v:'hypatia'}}],
 fbUser:null,cloudEnabled:()=>true,termLoading:false,termEntryPending:false,me:{name:'Nour'},
 AVATARS:['herophilus','hippocrates','erasistratus','asclepius','hypatia','hygieia','panacea','athena'],
 AVNAMES:{herophilus:'Herophilus of Alexandria',hippocrates:'Hippocrates of Kos',erasistratus:'Erasistratus of Ceos',asclepius:'Asclepius, god of medicine',hypatia:'Hypatia of Alexandria',hygieia:'Hygieia, goddess of health',panacea:'Panacea, goddess of remedies',athena:'Athena, goddess of wisdom'},
 AVCOLS:Array.from({length:8},(_,i)=>'var(--avatar-'+i+')'),avKey:a=>a.v||'athena',avSrc:k=>'ref/av/'+k+'.jpg',GOOGLE_MARK:'',
 MODULES:data.modules.map(m=>({...m,hex:'var(--tx-accent)'})),activeModules:()=>c.MODULES,
 TERMS:Array.from({length:6},(_,i)=>[1,2].map(s=>({id:'y'+(i+1)+'s'+s,year:i+1,semester:s,name:'Year '+(i+1)+' · '+(s===1?'1st':'2nd')+' semester'}))).flat(),activeTerm:'y4s2',termChoice:()=>null,
 S:{flags:{},hl:{},reports:{},sessLog:[],sched:{}},Q:{ids:Array.from({length:20},(_,i)=>'q'+i),i:7,shown:false,txt:'',peek:false},armed:null,
 PENS:[['yellow','Yellow'],['green','Green'],['pink','Pink'],['blue','Blue']],realId:x=>x,shareKey:q=>q.id,
 chapterName:()=> 'Maculopapular exanthems',bankPills:()=>'',qFigure:()=>'',applyHighlights(){},onStemSelect(){},THEORY_LOCKED:true,
 gradeCase:()=>({ok:false,got:1,total:2,hits:[true,false]}),
 REPORT_KINDS:[['key','The marked answer looks wrong'],['typo','A typo, or an option that makes no sense'],['exp','The explanation is wrong or contradicts itself'],['img','The picture is missing, cut off, or gives the answer away'],['other','Something else']],
 qById:()=>({id:'q0'}),isAnswered:id=>+id.slice(1)<6,isCorrect:id=>+id.slice(1)%2===0,
 showModal:h=>{c.output=h},hasSavedMock:()=>true,profileLoad:1,savedMockProblem:()=>null,
 sess:()=>null,sessDraft:{focus:25,brk:5,cycles:4,scope:'all'},dueNow:()=>Array(38),qsInModule:()=>[1],
 sessionTerm:()=> 'y4s2',accColor:()=> 'var(--tx-primary)',sessScopeIds:()=>[1],sessScopeName:()=> 'Pediatrics',
 phaseMs:()=>1500000,phaseLeft:()=>1080000,clMMSS:()=> '18:00',sessStats:()=>({n:12}),sessFocusMs:()=>420000,
 todayISO:()=> '2027-01-01',nextFreeDate:()=> '2027-01-05',activeSchedule:()=>c.schedule,
 };
c.MODULES.forEach(m=>m.term='y4s2');
vm.createContext(c);
function load(file,names){const s=fs.readFileSync(path.join(root,'ref',file+'.js'),'utf8');for(const name of names){const start=s.indexOf('function '+name+'(');if(start<0)throw Error(name);let rest=s.slice(start);const next=rest.slice(1).search(/^(?:async function |function |const |let )/m);if(next>=0)rest=rest.slice(0,next+1);vm.runInContext(rest,c,{filename:name});}}
load('gate',['avFrame','avHTML','gateSignInStep','gateProfileStep','inAppBrowser','drawProfileEditor','manageProfiles'].filter(x=>x!=='inAppBrowser'));
c.inAppBrowser=()=>false;
load('theory',['termName','termFields','termPublished','termChips','gateTermStep','showTermPicker','vEmptyTerm']);
load('sessions',['sessRing','vSession','vSchedule','trackRow','fmtShort','buildSchedule','vMoved']);
load('quiz',['markbar','vCase','openReport','openJump','offerMockResume','vFlagged']);
const out={};function capture(name,fn){c.output='';const p={innerHTML:'',querySelector:()=>null};const result=fn(p);out[name]=c.output||p.innerHTML||result;}
capture('signin',()=>c.gateSignInStep());c.profilesSaved=c.profiles;c.profiles=[];capture('signin-new',()=>c.gateSignInStep());c.profiles=c.profilesSaved;
c.inAppBrowser=()=>true;capture('signin-embedded',()=>c.gateSignInStep());c.inAppBrowser=()=>false;
c.location.protocol='file:';capture('signin-file',()=>c.gateSignInStep());c.profiles=[];capture('signin-file-new',()=>c.gateSignInStep());c.profiles=c.profilesSaved;c.location.protocol='https:';
capture('profiles',()=>c.gateProfileStep());c.fbUser={displayName:'Nour'};capture('profiles-signed',()=>c.gateProfileStep());c.fbUser=null;
c.profiles=[];capture('profiles-empty',()=>c.gateProfileStep());c.profiles=c.profilesSaved;
c.cloudEnabled=()=>false;capture('profiles-offline',()=>c.gateProfileStep());c.cloudEnabled=()=>true;
c.termLoading=true;capture('profiles-loading',()=>c.gateProfileStep());c.termLoading=false;
c.draft={id:'a',name:'Nour',av:{t:'g',v:'athena',c:'var(--gold)',f:'plain'},pin:'1234'};
capture('profile-edit',()=>c.drawProfileEditor(true));c.draft.av.t='p';c.draft.av.v='ref/av/athena.jpg';capture('profile-upload',()=>c.drawProfileEditor(true));c.draft.name='';capture('profile-new',()=>c.drawProfileEditor(false));
capture('manage-profiles',()=>c.manageProfiles());capture('term-picker',()=>c.gateTermStep());capture('term-settings',()=>c.showTermPicker());c.termFields.pick={year:1,semester:1};capture('term-unpublished',()=>c.termChips());
c.activeTerm='y1s1';capture('empty-term',p=>c.vEmptyTerm(p));c.activeTerm='y4s2';
c.QUESTIONS=data.resultsWrong.slice(0,4);c.QUESTIONS.forEach(q=>c.S.flags[q.id]=true);capture('flagged',p=>c.vFlagged(p));c.S.flags={};capture('flagged-empty',p=>c.vFlagged(p));
capture('session',p=>c.vSession(p));c.sess=()=>({phase:'focus',cycle:1,plan:{cycles:4},scope:'all'});capture('session-running',p=>c.vSession(p));c.sess=()=>({phase:'break',paused:true,cycle:1,plan:{cycles:4},scope:'all'});capture('session-paused',p=>c.vSession(p));
c.S.sessLog=[{start:NOW,focusMin:50,cycles:2,answered:40,correct:30,completed:true}];capture('session-log',p=>c.vSession(p));
c.schedule=[{date:'2027-01-01',items:[{label:'Pediatrics',text:'Maculopapular exanthems'},{label:'ENT',text:'Otalgia'}]},{date:'2027-01-02',items:[]},{date:'2027-01-03',items:[{label:'Ophthalmology',text:'specimen text'}]},{date:'2027-01-04',items:[]}];
c.S.sched={'2027-01-01|0':'done','2027-01-01|1':'missed'};
capture('schedule',p=>c.vSchedule(p));c.S.editSched=true;capture('schedule-edit',p=>c.vSchedule(p));c.S.editSched=false;
capture('moved',p=>c.vMoved(p));const sched=c.schedule;c.schedule=[];capture('schedule-empty',p=>c.vSchedule(p));capture('moved-empty',p=>c.vMoved(p));c.schedule=sched;
const build=c.buildSchedule;c.buildSchedule=()=>({catchups:[{date:'2027-01-01',to:null,label:'ENT',text:'Otalgia'}],capacity:0,overflow:1});capture('moved-overflow',p=>c.vMoved(p));c.buildSchedule=build;
const q={id:'specimen-case',chapter:'specimen',module:'pediatrics',stem:'specimen text',answer:'specimen text',keys:[{label:'specimen text'},{label:'specimen text'}]};c.chapterName=()=> 'Specimen case';
capture('case',p=>c.vCase(p,q,c.MODULES[3],null));c.S.hl[q.id]=[{}];capture('case-previous',p=>c.vCase(p,q,c.MODULES[3],{text:'specimen text',got:1,total:2}));c.Q.shown=true;capture('case-answered',p=>c.vCase(p,q,c.MODULES[3],null));c.Q.peek=true;capture('case-revealed',p=>c.vCase(p,q,c.MODULES[3],null));c.Q.peek=false;c.gradeCase=()=>({ok:true,got:2,total:2,hits:[true,true]});capture('case-correct',p=>c.vCase(p,q,c.MODULES[3],null));c.gradeCase=()=>({ok:false,got:0,total:2,hits:[false,false]});c.Q.i=19;c.S.flags[q.id]=true;capture('case-last',p=>c.vCase(p,q,c.MODULES[3],null));c.Q.i=7;
capture('jump',()=>c.openJump());c.Q.exam={picked:{q0:1}};capture('jump-exam',()=>c.openJump());c.Q.exam=null;
capture('report',()=>c.openReport('q0'));
c.S.mockResume={paper:{exam:{end:NOW+600000}}};capture('mock-resume',()=>c.offerMockResume());c.S.mockResume.paper.exam.end=0;capture('mock-expired',()=>c.offerMockResume());
out.toast='<div role="status">Flagged</div>';
process.stdout.write(JSON.stringify(out));
