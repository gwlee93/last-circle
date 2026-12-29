# CENTURYFALL 토스(앱인토스) 버전

웹 게임(`../index.html`)을 토스용으로 바꿔 업로드 파일(`centryfall.ait`)을 만듭니다. 게임 본체는 고치지 않고 `make.py`와 `toss.js`에서만 바꿉니다.

    npm install
    npm run build     # centryfall.ait 생성

만든 파일은 앱인토스 콘솔에 올립니다. `apps-in-toss.config.ts`의 `appName`과 `toss.js`의 `APP`은 콘솔에 등록한 앱 이름과 똑같아야 합니다.

같이 하기(방, 친구)는 들어 있고 음성채팅은 뺐습니다. 방 목록은 웹 버전과 따로입니다.
