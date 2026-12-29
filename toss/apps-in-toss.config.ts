import { defineConfig } from '@apps-in-toss/web-framework/config';

// appName은 앱인토스 콘솔에 등록한 이름과 똑같아야 합니다.
export default defineConfig({
  appName: 'centryfall',
  permissions: [],
  navigationBar: { withBackButton: false, withHomeButton: false, withTitle: false, transparentBackground: true, theme: 'dark' },
  webView: { allowsInlineMediaPlayback: true, mediaPlaybackRequiresUserAction: false, bounces: false, pullToRefreshEnabled: false, overScrollMode: 'never', allowsBackForwardNavigationGestures: false },
  webBundleDir: 'dist',
});
