// ═══════════════════════════════════════════════════════════════
//  Prestige Limousine — Firebase + EmailJS Configuration
//
//  SETUP INSTRUCTIONS  (one-time, ~10 minutes):
//
//  1. Firebase:
//     a. Go to https://console.firebase.google.com
//     b. Click "Add project" → name it "prestige-limousine"
//     c. Disable Google Analytics → Create project
//     d. In the left sidebar → Build → Firestore Database
//        → Create database → Start in TEST mode → Done
//     e. Build → Authentication → Get started
//        → Sign-in method → Email/Password → Enable → Save
//     f. Authentication → Users → Add user
//        Email: kabondobenjamin11@gmail.com
//        Password: (choose a strong password)
//     g. Project Settings (gear icon) → General → Your apps
//        → </> Web → Register app → Copy the firebaseConfig object
//        → Paste the values below
//
//  2. EmailJS (free, sends notification emails to admin):
//     a. Go to https://www.emailjs.com → Sign up free
//     b. Email Services → Add New Service → Gmail
//        → Connect your kabondobenjamin11@gmail.com
//        → Copy the Service ID below
//     c. Email Templates → Create New Template
//        Subject: New Booking: {{service}} – {{full_name}}
//        Body (HTML):
//          <h2>New Prestige Limousine Booking</h2>
//          <p><b>Name:</b> {{full_name}}</p>
//          <p><b>Phone:</b> {{phone}}</p>
//          <p><b>Email:</b> {{client_email}}</p>
//          <p><b>Service:</b> {{service}}</p>
//          <p><b>Date:</b> {{date}} at {{time}}</p>
//          <p><b>Pickup:</b> {{pickup}}</p>
//          <p><b>Quote:</b> {{quote}}</p>
//          <p><b>Notes:</b> {{notes}}</p>
//        Save → copy Template ID
//     d. Account → API Keys → copy Public Key
//
// ═══════════════════════════════════════════════════════════════

const FIREBASE_CONFIG = {
  apiKey:            "PASTE_YOUR_API_KEY",
  authDomain:        "PASTE_YOUR_AUTH_DOMAIN",
  projectId:         "PASTE_YOUR_PROJECT_ID",
  storageBucket:     "PASTE_YOUR_STORAGE_BUCKET",
  messagingSenderId: "PASTE_YOUR_SENDER_ID",
  appId:             "PASTE_YOUR_APP_ID"
};

const EMAILJS_CONFIG = {
  serviceId:  "PASTE_YOUR_SERVICE_ID",   // e.g. "service_abc123"
  templateId: "PASTE_YOUR_TEMPLATE_ID",  // e.g. "template_xyz789"
  publicKey:  "PASTE_YOUR_PUBLIC_KEY"    // e.g. "abcDEF123..."
};

const ADMIN_CONFIG = {
  email: "kabondobenjamin11@gmail.com",
  phone: "+16822476998"
};
