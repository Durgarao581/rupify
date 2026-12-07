/* Rupify settings you can change without rebuilding.
   1. AdSense: after approval, paste your publisher id and the ad unit ids you create in AdSense.
      Leave an ad unit id empty to keep that spot hidden.
   2. Affiliates: paste a partner URL to show that box on the matching calculator pages. */
window.RUPIFY_CONFIG = {
  adsenseClient: "",            // e.g. "ca-pub-1234567890123456"
  adSlots: {
    leader: "",                 // below the page title
    incontent: "",              // between the calculator and the article
    article: ""                 // inside the article text
  },
  affiliates: {
    sip:           { url: "", label: "Start a SIP", text: "" },
    home_loan:     { url: "", label: "Compare home loans", text: "" },
    personal_loan: { url: "", label: "Compare personal loans", text: "" },
    car_loan:      { url: "", label: "Compare car loans", text: "" },
    fd:            { url: "", label: "Compare FD rates", text: "" }
  }
};
