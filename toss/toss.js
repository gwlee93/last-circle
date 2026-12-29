/* 토스 앱과 게임을 잇는다. 토스 밖(일반 브라우저)에서는 조용히 건너뛴다. */
import '@fontsource/black-han-sans/400.css';
import '@fontsource/noto-sans-kr/400.css';
import '@fontsource/noto-sans-kr/700.css';
import { Game, User, Screen, SafeArea, Storage, Share, graniteEvent } from '@apps-in-toss/web-framework';

const APP = 'centryfall', KEY = 'lastcircle', css = document.documentElement.style;
const soft = async f => { try { return await f(); } catch (e) { return undefined; } };
const wait = (p, ms) => Promise.race([p, new Promise(r => setTimeout(r, ms))]);
const inToss = window.ReactNativeWebView != null;

/* 노치와 토스 닫기 버튼을 피할 자리 */
const SAF = window.SAF = { t: 0, r: 0, b: 0, l: 0, c: 0 };
let ins = {};
function safe(v) {
  if (v) ins = v;
  const land = innerWidth > innerHeight;
  SAF.t = ins.top || 0; SAF.r = ins.right || 0; SAF.b = ins.bottom || 0; SAF.l = ins.left || 0; SAF.c = inToss ? 44 : 0;
  for (const [k, n] of [['--st', SAF.t], ['--sr', SAF.r], ['--sb', SAF.b], ['--sl', SAF.l], ['--cap', SAF.c], ['--capv', land ? 0 : SAF.c]]) css.setProperty(k, n + 'px');
  dispatchEvent(new Event('tosssafe'));
}
{ try { safe(SafeArea.get()); } catch (e) { safe(); } }
try { SafeArea.subscribe({ onEvent: safe }); } catch (e) {}
addEventListener('resize', () => safe());

let tm = 0, last = '';
const flush = () => { clearTimeout(tm); tm = 0; if (last) { const q = last; last = ''; soft(() => Storage.setItem(KEY, q)); } };
const $ = id => document.getElementById(id);
const TOSS = window.TOSS = {
  on: inToss, user: '',
  score(n) { if (inToss) soft(() => Game.setLeaderboardScore({ score: String(Math.round(n)) })); },
  async rank(b) { let ok = false; try { ok = Game.openLeaderboard.isSupported(); if (ok) await Game.openLeaderboard(); } catch (e) { ok = false; } if (!ok) b.textContent = '지금은 순위표를 열 수 없습니다'; },
  back() {}, quit() {},
  save(q) { last = q; if (!tm) tm = setTimeout(flush, 1500); },
  ask(on) { $('tossAsk').hidden = !on; },
  async share(message) { const url = await soft(() => Share.createLink({ path: 'intoss://' + APP })); await soft(() => Share.sendMessage({ message: url ? message + '\n' + url : message })); },
};
document.addEventListener('visibilitychange', () => { if (document.hidden) flush(); });
$('tossNo').onclick = () => TOSS.ask(0);
$('tossYes').onclick = async () => { TOSS.quit(); flush(); await wait(soft(() => Screen.setAwakeMode({ enabled: false })), 400); await soft(() => Screen.close()); };
try { graniteEvent.addEventListener('backEvent', { onEvent: () => TOSS.back(), onError() {} }); } catch (e) {}

(async () => {
  if (inToss) {
    soft(() => Screen.setAwakeMode({ enabled: true })); soft(() => Screen.setIosSwipeBack({ isEnabled: false }));
    /* 게임 로그인: 창을 띄우지 않고 사용자를 구분하는 값만 받는다 */
    soft(() => User.getAnonymousKey()).then(q => { if (q && q.hash) TOSS.user = q.hash; });
    let own = null; try { own = localStorage.getItem(KEY); } catch (e) {}
    if (!own) { const q = await wait(soft(() => Storage.getItem(KEY)), 1500); if (q) { try { localStorage.setItem(KEY, q); } catch (e) {} } }
  }
  const el = document.createElement('script'); el.src = './game.js'; document.body.appendChild(el);
})();
