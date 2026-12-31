"""웹 게임(../index.html)을 토스용으로 바꾼다. 게임 본체는 고치지 않고 여기서만 바꾼다."""
import os, re, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1] if len(sys.argv)>1 else os.environ.get('GAME', os.path.join(H, '..'))
s = open(os.path.join(G, 'index.html'), encoding='utf-8').read()
def r(a, b, n=1):
    global s
    assert s.count(a)==n, (s.count(a), a[:80]); s = s.replace(a, b)
r('content="width=device-width, initial-scale=1, user-scalable=no"', 'content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover"')
s = re.sub(r'<link rel="manifest".*?<meta name="theme-color"[^>]*>\n', '', s)
s = re.sub(r'<meta name="claude:[^>]*>\n?', '', s); s = re.sub(r'<link [^>]*fonts\.googleapis[^>]*>\n?', '', s)   # 글꼴은 파일에 함께 담는다
# 화면 가장자리: --st 위, --sr 오른쪽, --sb 아래, --sl 왼쪽, --cap 토스 닫기 버튼 높이
r('</style>\n</head>', '''
:root{--st:0px;--sr:0px;--sb:0px;--sl:0px;--cap:0px;--capv:0px}
.tl,.tc,#trBar,.big,.tut,#twPick{margin-top:var(--st)} .mm,.util,.vpop,.bag{margin-top:calc(var(--st) + var(--cap));margin-right:var(--sr)}
.tl,.bl,#trBar,.tip{margin-left:var(--sl)} .br{margin-right:var(--sr);margin-bottom:var(--sb)} .bl,.tip{margin-bottom:var(--sb)}
.nogun .br{margin-left:var(--sl)} .veil{border:0 solid transparent;border-width:calc(var(--st) + var(--capv)) var(--sr) var(--sb) var(--sl)}
@media (max-width:600px){ .tc{margin-left:var(--sl)} }
.veil{background-origin:border-box} .veil.lob{border-top-width:var(--st)}
#voiceBtn,#voicePop,#cardLink,#cardSave{display:none!important}
#tossAsk{position:absolute;inset:0;z-index:40;display:flex;align-items:center;justify-content:center;background:rgba(6,10,16,.72)} #tossAsk[hidden]{display:none}
#tossAsk>div{width:min(320px,calc(100% - 40px));background:#182230;border:1px solid var(--line);border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:14px;text-align:center} #tossAsk b{font-size:18px} #tossAsk .row2{display:flex;gap:8px} #tossAsk button{flex:1;min-height:48px;border:0;border-radius:12px;background:var(--mine);color:#1a0d02;font:700 16px var(--font-body);cursor:pointer} #tossAsk button.sub{background:#2a3646;color:#fff}
</style>
</head>''')
# 지도 자리도 같은 만큼 옮긴다
r('mx0 = cw-16-ms, my0 = 10, f = ms/WORLD;', 'mx0 = cw-16-ms-SAF.r, my0 = 10+SAF.t+SAF.c, f = ms/WORLD;')
r('const S = Math.min(cw-28, ch-150), bx = (cw-S)/2, by = 66,', 'const S = Math.min(cw-28-SAF.l-SAF.r, ch-150-SAF.t-SAF.b), bx = (cw-S)/2, by = 66+SAF.t,')
r('const TOUCH = matchMedia(', 'const SAF = window.SAF; addEventListener("tosssafe", () => resize());\nconst TOUCH = matchMedia(')
r('y:Math.min(ch*.2, 128)*.56, r:', 'y:SAF.t+Math.min(ch*.2, 128)*.56, r:')
# 저장: 토스 저장소에도 함께 남긴다
r("const saveP = () => { try{ localStorage.setItem('lastcircle', JSON.stringify(P)); }catch(e){} };", "const saveP = () => { const q = JSON.stringify(P); try{ localStorage.setItem('lastcircle', q); }catch(e){} TOSS.save(q); };")
# 같이 하기: 음성만 뺀다. 토스판은 검토를 거쳐 올라가 웹과 버전이 달라질 수 있으므로 방 목록을 따로 쓴다
r("const APP = 'last-circle.gwlee93.v1'", "const APP = 'last-circle.gwlee93.toss1'")
r("'net.js?3'", "'net.js'")
i = s.index(",\n    voice:{add:(st,to)=>room.addStream("); j = s.index('}};', i); s = s[:i]+'};'+s[j+3:]
r("vcCan = () => vcRoom() || vcMates().length>0;", "vcCan = () => false;")
r(' · T 내 마이크', '')
# 자랑하기: 우리 사이트 주소 대신 토스 공유 창
r("const LINK = 'https://gwlee93.github.io/last-circle/';", "const LINK = '토스에서 센추리폴 검색';")
i = s.index('function cardSend(){'); j = s.index('\n', i); s = s[:i]+"function cardSend(){ TOSS.share('CENTURYFALL '+resTitle()+' '+result.kills+'처치! 같이 해요'); }"+s[j:]
r("${can ? '<button type=\"button\" id=\"cardSend\">보내기</button>' : ''}", '<button type="button" id="cardSend">보내기</button>')
# 순위표: 한 판이 끝날 때마다 티어 점수를 올린다
r("if(rank===1 && !G.tw) P.wins++; P.best = Math.max(P.best, KL); saveP();", "if(rank===1 && !G.tw) P.wins++; P.best = Math.max(P.best, KL); saveP(); TOSS.score(P.rp);")
r("      ${attView()}\n      ${tier()}", "      ${attView()}\n      ${tier()}\n      ${TOSS.on ? '<button type=\"button\" class=\"sub\" id=\"tossRank\">토스 순위표 보기</button>' : ''}")
r("  else if(b.id==='trEnd') leaveRoom();", "  else if(b.id==='tossRank') TOSS.rank(b); else if(b.id==='trEnd') leaveRoom();")
# 화면을 벗어나면 모든 소리를 바로 멈추고, 돌아오면 다시 켠다
r("document.addEventListener('visibilitychange', () => { audSee = null;", "document.addEventListener('visibilitychange', () => { if(document.hidden && AC) AC.suspend(); audSee = null;")
# 사용한 자료: 쓰지 않는 연결 자료와 바깥 링크를 뺀다
i = s.index('<br><a href="https://github.com/gwlee93/last-circle/blob/main/LICENSES.txt"'); j = s.index('</a>', s.index('개인정보처리방침', i))+4; s = s[:i]+'<br>글꼴: Black Han Sans, Noto Sans KR (SIL OFL 1.1)'+s[j:]
# 뒤로 가기: 판 중이면 멈춤, 첫 화면이면 종료 확인
r('</script>\n</body>', '''TOSS.back = () => { if(!$('tossAsk').hidden) return TOSS.ask(0); if(mapOpen){ mapOpen = false; return; } if(bagOpen){ bagOpen = false; return; } if(state==='play' && !result && !(G && G.tr)){ if(paused) return TOSS.ask(1); pauseSet(true); return; } if(state==='room'){ leaveRoom(); return; } if(state==='home' && homeTab!=='play'){ homeTab = 'play'; veil(); return; } TOSS.ask(1); };
TOSS.quit = () => { try{ if(NET.roomId) exitRun(); else if(canRun()) saveRun(); saveP(); }catch(e){} };
</script>
</body>''')
r('</main>', '  <div id="tossAsk" role="dialog" aria-label="게임 종료 확인" hidden><div><b>게임을 끝낼까요?</b><span>하던 판과 기록은 저장됩니다.</span><div class="row2"><button type="button" class="sub" id="tossNo">계속하기</button><button type="button" id="tossYes">끝내기</button></div></div></div>\n</main>')
# 본문 코드는 파일로 떼어, 토스 저장소를 읽은 다음에 시작한다
a = s.index('<script>'); b = s.rindex('</script>'); js = s[a+8:b]; s = s[:a]+'<script type="module" src="/toss.js"></script>'+s[b+9:]
P = os.path.join(H, 'public'); shutil.rmtree(P, ignore_errors=True); os.makedirs(os.path.join(P, 'assets'))
for f in ('chars2.png', 'tiles.png'): shutil.copy(os.path.join(G, 'assets', f), os.path.join(P, 'assets', f))
with open(os.path.join(P, 'LICENSES.txt'), 'w', encoding='utf-8') as f:
    f.write('그림: Kenney Topdown Shooter (https://kenney.nl), CC0 1.0\n')
    L = open(os.path.join(G, 'LICENSES.txt'), encoding='utf-8').read(); f.write('\n'+L[L.index('== net.js에 포함: Trystero'):]+'\n')
    for n in ('black-han-sans', 'noto-sans-kr'): f.write('\n== '+n+' ==\n'+open(os.path.join(H, 'node_modules', '@fontsource', n, 'LICENSE'), encoding='utf-8').read())
shutil.copy(os.path.join(G, 'net.js'), P)
open(os.path.join(P, 'game.js'), 'w', encoding='utf-8').write(js); open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(s)
left = [u for u in set(re.findall(r'https?://[\w./-]+', s+js))]; print('남은 바깥 주소:', left)
