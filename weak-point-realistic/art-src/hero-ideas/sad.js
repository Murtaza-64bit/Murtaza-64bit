const {chromium}=require('playwright');const K='#08080d',D='#15151f',M='#252533',L='#3a3a4e',W='#e9e6da',S='#9aa0b8',S2='#555b74',R='#7f93dc';
// الأرض عند y=88، الوجه لليمين
const A=[
// 1 المنحني: رأس مطأطئ، عين واحدة، يجر سيفاً أطول منه
`<path fill="${S2}" d="M33 58L4 86L1 90L8 88L37 62Z"/><path fill="${S}" d="M33 58L4 86L12 82L36 60Z"/><path fill="${K}" d="M17 73l5 1-2 4z"/><path fill="${M}" d="M30 55l8 8-2 2-8-8z"/>
<path fill="${K}" d="M44 30Q34 34 32 48L29 74L25 87L31 84L35 88L40 85L45 88L50 84L55 87L55 70Q57 48 53 36Z"/>
<path fill="${D}" d="M39 44Q36 60 35 80L38 82Q39 62 43 46ZM47 52L47 82L50 80L50 52Z"/>
<path fill="${K}" d="M36 31Q35 14 49 12Q60 12 64 24L67 33Q62 38 55 38Q44 40 36 31Z"/><path fill="${D}" d="M39 27Q40 17 49 15Q44 20 43 29Z"/><path fill="${M}" d="M35 33Q46 41 62 37L60 42Q46 46 34 38Z"/>
<path fill="${K}" d="M36 42L32 54L35 61L39 60L39 50L43 44Z"/><path fill="${W}" d="M58 29h4v2h1v2h-3v-1h-2z"/>`,
// 2 بلا وجه: نحيل طويل، يتكئ على السيف، ولا يظهر منه سوى ضوء خافت
`<path fill="${K}" d="M43 27Q34 31 33 46L35 60L31 88L40 88L43 66L46 88L54 88L52 58L55 42Q54 30 49 27Z"/>
<path fill="${D}" d="M38 40Q36 48 38 58L41 58Q39 48 42 40Z"/>
<path fill="${K}" d="M39 26Q36 10 47 8Q58 9 59 20Q60 28 52 31Q43 32 39 26Z"/><path fill="${D}" d="M42 21Q42 13 48 11Q46 15 45 23Z"/>
<path fill="${M}" d="M36 30Q46 36 56 29L57 35Q46 41 35 36Z"/><path fill="${M}" d="M36 33L29 40L26 56L23 72L28 69L30 74L33 56L38 42Z"/><path fill="${L}" d="M33 38L29 52L27 64L29 62L32 50L36 40Z"/>
<path fill="${K}" d="M52 36L63 46L63 50L59 51L50 43Z"/><path fill="${S2}" d="M61 52h5L65 86L63 90L62 86Z"/><path fill="${S}" d="M61 52h2L63 88L62 86Z"/><path fill="${M}" d="M57 50h13v2.5h-13zM62 42h3v9h-3z"/><path fill="${K}" d="M62 66l4 2-2 3 2 2-4 1z"/>
<path fill="${W}" d="M53 21h3v1h-3z"/>`,
// 3 الملفوف: جسم صغير ووشاح طويل يجره على الأرض
`<path fill="${M}" d="M38 52L24 62L14 78L0 86L6 87L2 90L20 88L28 74L42 62Z"/><path fill="${L}" d="M36 55L25 65L17 79L9 85L19 83L27 69L40 60Z"/>
<path fill="${K}" d="M35 56L54 56L58 80L53 78L50 82L45 79L41 83L38 79L33 81Z"/><path fill="${K}" d="M38 78h6v10h-8v-3h2zM48 78h6v7h3v3h-9z"/>
<path fill="${K}" d="M30 46Q27 24 45 22Q62 24 61 46Q58 56 46 57Q34 56 30 46Z"/><path fill="${D}" d="M34 40Q34 29 43 26Q39 31 38 42Z"/>
<path fill="${M}" d="M29 46Q44 53 62 45L62 54Q46 63 30 55Z"/><path fill="${L}" d="M33 50Q46 56 60 50L60 52Q46 58 33 52Z"/>
<path fill="${W}" d="M47 40h5v1h-1v3h-3v-2h-1zM56 40h4v2h-1v2h-2v-3h-1z"/>
<path fill="${K}" d="M52 60L60 66L58 70L50 66Z"/><path fill="${S2}" d="M57 64L62 66L70 86L70 90L66 87Z"/><path fill="${S}" d="M57 64L59 65L68 87L66 87Z"/><path fill="${M}" d="M54 66l9-4 1 2-9 4z"/>`];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:288,height:100}});
await p.setContent(`<body style="margin:0;background:transparent"><svg width="288" height="100" shape-rendering="crispEdges">${A.map((a,i)=>`<g transform="translate(${12+i*96} 4)">${a}</g>`).join('')}</svg>`);await p.screenshot({path:'ip/sad.png',omitBackground:true});await b.close()})()
