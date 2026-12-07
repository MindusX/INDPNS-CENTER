/* INDPNS: fill in these values before publishing. Never put a secret key here: this file is public. */
window.SITE_CONFIG = {
  email: "",            // public inbox for the contact links and the email fallback of the form
  whatsapp: "",         // international format, digits only, e.g. country code + number
  formEndpoint: "https://forge.indpns.com/api/forms/studio/contact", // mail backend (Mindus Forge): see README, section "Contact form"
  formProvider: "Mindus Forge (INDPNS)", // processor named in the privacy policy
  social: { x: "", linkedin: "", github: "", facebook: "" },
  legal: {
    entity: "",         // legal name of the publisher
    status: "",         // legal form
    address: "",
    registration: "",
    taxId: "",
    director: "",       // person responsible for publication
    jurisdiction: "",   // governing law and competent courts
    privacyEmail: "",
    retention: "",      // e.g. how long inquiries are kept
    updated: ""         // date of last legal review
  }
};
