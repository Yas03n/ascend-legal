/* Ascend social accounts — the ONE place to edit them.
   Real handles as of 2026-10-19: Instagram and TikTok are @ascend.ios, YouTube is @Ascend-iOS (the
   same handles the app's Profile screen links to). The rest are placeholders:
   leave a value empty and its icon is hidden everywhere on the site until you
   fill it in. */
window.ASCEND_SOCIAL = {
  instagram: 'https://www.instagram.com/ascend.ios',
  tiktok: 'https://www.tiktok.com/@ascend.ios',
  youtube: 'https://www.youtube.com/@Ascend-iOS',
  x: '',         // ASCEND_X_URL — not created yet
  facebook: '',  // ASCEND_FACEBOOK_URL — not created yet
  email: 'mailto:support@ascendfitness.ai',
};
// App Store listing ("Ascend: Workout & Meal Planner" from 1.1.5); the id-only URL survives renames.
// ct = the campaign token App Store Connect reports per page: <body data-ct="homepage">, or a
// data-ct on one link (the homepage footer) to tell two links on the same page apart.
window.ASCEND_APP_STORE = function (ct) {
  return 'https://apps.apple.com/app/apple-store/id6790593276?pt=129156151&ct=' + encodeURIComponent(ct || 'website') + '&mt=8';
};
window.ASCEND_APP_STORE_URL = window.ASCEND_APP_STORE(document.body && document.body.getAttribute('data-ct'));

// Website analytics (assets/js/analytics.js). Empty = off. Set to the GoatCounter count URL,
// e.g. 'https://<code>.goatcounter.com/count', once the account exists AND the privacy
// policy's "This website" line is published.
window.ASCEND_ANALYTICS = { goatcounter: '' };
