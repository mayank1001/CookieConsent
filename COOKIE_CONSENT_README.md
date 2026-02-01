# Cookie Consent System for DAP-Hub.com

## Overview
A complete, GDPR & CCPA compliant cookie consent system designed specifically for dap-hub.com. Features a clean, professional design matching your existing brand aesthetic with glassmorphism effects and the Manrope font family.

## Features
✅ **Complete Compliance**: GDPR & CCPA compliant with granular consent controls  
✅ **Professional Design**: Matches dap-hub.com aesthetic with glassmorphism and clean typography  
✅ **Three Cookie Categories**:
  - Essential (Always enabled)
  - Analytics (User controlled)
  - Marketing (User controlled)  
✅ **User Controls**:
  - Accept All / Reject All quick actions
  - Granular preference management
  - Persistent settings via localStorage
  - Re-open preferences anytime via Settings button
✅ **Backend Tracking**: API endpoints for compliance record-keeping and analytics

## Components

### Frontend Components

#### 1. CookieContext (`/app/frontend/src/context/CookieContext.jsx`)
Global state management for cookie preferences using React Context API.
- Manages consent state across the application
- Persists preferences to localStorage
- Sends consent data to backend for compliance tracking

#### 2. CookieBanner (`/app/frontend/src/components/CookieBanner.jsx`)
Initial consent banner shown to first-time visitors.
- Appears at bottom of screen after 1-second delay
- Glassmorphism effect with backdrop blur
- Three action buttons: Accept All, Reject All, Manage
- Mobile responsive with stacked layout

#### 3. CookiePreferences (`/app/frontend/src/components/CookiePreferences.jsx`)
Detailed preferences modal for granular control.
- Toggle switches for Analytics and Marketing cookies
- Essential cookies always enabled (disabled switch)
- Clear descriptions for each category
- Cancel and Save actions

#### 4. CookieSettingsButton (`/app/frontend/src/components/CookieSettingsButton.jsx`)
Persistent button allowing users to reopen preferences.
- Fixed position (bottom-right corner)
- Only visible after initial consent given
- Settings icon with label for clarity

### Backend Components

#### 1. Cookie Consent Model (`/app/backend/models.py`)
Pydantic models for data validation:
- `CookieConsent`: Full consent record with metadata
- `CookieConsentCreate`: Input validation for API

#### 2. API Endpoints (`/app/backend/server.py`)

**POST `/api/cookie-consent`**
Saves user consent preferences for compliance tracking.
```bash
curl -X POST https://your-domain.com/api/cookie-consent \
  -H "Content-Type: application/json" \
  -d '{
    "preferences": {
      "essential": true,
      "analytics": true,
      "marketing": false
    }
  }'
```

**GET `/api/cookie-consent/stats`**
Returns aggregated consent statistics.
```bash
curl -X GET https://your-domain.com/api/cookie-consent/stats
```

Response:
```json
{
  "total_consents": 150,
  "analytics_acceptance_rate": 67.5,
  "marketing_acceptance_rate": 45.2
}
```

## Integration Guide

### For dap-hub.com Integration

1. **Copy Components to Your Project**:
```bash
# Copy frontend components
cp -r /app/frontend/src/context/CookieContext.jsx YOUR_PROJECT/src/context/
cp -r /app/frontend/src/components/CookieBanner.jsx YOUR_PROJECT/src/components/
cp -r /app/frontend/src/components/CookiePreferences.jsx YOUR_PROJECT/src/components/
cp -r /app/frontend/src/components/CookieSettingsButton.jsx YOUR_PROJECT/src/components/

# Copy backend components
cp /app/backend/models.py YOUR_PROJECT/backend/
```

2. **Update Your Main App Component**:
```jsx
import { CookieProvider } from './context/CookieContext';
import { CookieBanner } from './components/CookieBanner';
import { CookiePreferences } from './components/CookiePreferences';
import { CookieSettingsButton } from './components/CookieSettingsButton';

function App() {
  return (
    <CookieProvider>
      <div className="App">
        {/* Your existing app content */}
        <CookieBanner />
        <CookiePreferences />
        <CookieSettingsButton />
      </div>
    </CookieProvider>
  );
}
```

3. **Add Backend Routes**:
Add the cookie consent endpoints from `server.py` to your FastAPI application.

4. **Add Manrope Font** (if not already present):
```css
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap');
```

## Usage in Your Application

### Check User Consent Status
```javascript
import { useCookie } from './context/CookieContext';

function YourComponent() {
  const { preferences, consentGiven } = useCookie();
  
  // Load analytics only if user consented
  useEffect(() => {
    if (preferences.analytics) {
      // Load Google Analytics or other analytics
      loadAnalytics();
    }
  }, [preferences]);
  
  // Load marketing scripts only if user consented
  useEffect(() => {
    if (preferences.marketing) {
      // Load marketing pixels, ads, etc.
      loadMarketingScripts();
    }
  }, [preferences]);
}
```

### Programmatically Open Preferences
```javascript
const { openPreferences } = useCookie();

// Add to your footer or privacy policy page
<button onClick={openPreferences}>
  Cookie Settings
</button>
```

## Design Customization

The design matches dap-hub.com's aesthetic but can be customized:

### Colors
Currently uses Tailwind CSS design tokens. Update in `/app/frontend/src/index.css`:
```css
:root {
  --background: 0 0% 100%;
  --foreground: 0 0% 3.9%;
  --primary: 0 0% 9%;
  /* ... other colors */
}
```

### Typography
Using Manrope font. Change in components:
```jsx
className="font-['Manrope',sans-serif]"
```

### Position
Cookie Settings Button position can be adjusted:
```jsx
// CookieSettingsButton.jsx
className="fixed bottom-4 right-4 z-[9999]"
// Change bottom-4 right-4 to your preferred position
```

## Data Storage

### Frontend (localStorage)
Key: `daphub_cookie_consent`
```json
{
  "preferences": {
    "essential": true,
    "analytics": true,
    "marketing": false
  },
  "timestamp": "2026-02-01T02:01:48.030Z"
}
```

### Backend (MongoDB)
Collection: `cookie_consents`
```json
{
  "id": "uuid-v4",
  "preferences": {
    "essential": true,
    "analytics": true,
    "marketing": false
  },
  "timestamp": "2026-02-01T02:01:48.030Z",
  "ip_address": "192.168.1.1",
  "user_agent": "Mozilla/5.0...",
  "user_id": null,
  "session_id": null
}
```

## Compliance Notes

### GDPR Compliance ✅
- Explicit consent required before non-essential cookies
- Granular control over cookie categories
- Ability to withdraw consent anytime
- Records of consent maintained in backend
- Clear information about cookie usage

### CCPA Compliance ✅
- "Reject All" option available
- Users can opt-out of data collection
- Consent choices are persistent
- Easy access to update preferences

## Testing

All components include `data-testid` attributes for easy testing:
- `cookie-banner`
- `banner-accept-all-btn`
- `banner-reject-all-btn`
- `banner-manage-btn`
- `cookie-preferences-modal`
- `analytics-switch`
- `marketing-switch`
- `cookie-settings-button`

## Browser Support
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance
- Lightweight: ~10KB gzipped
- No external dependencies beyond React and Tailwind
- LocalStorage for fast consent checks
- Async backend tracking (doesn't block UI)

## Accessibility
- Keyboard navigation support
- ARIA labels on all interactive elements
- Focus management in modal
- Screen reader friendly

## Support
For issues or questions about this cookie consent system, refer to:
- Design Guidelines: `/app/design_guidelines.json`
- Testing Report: `/app/test_reports/iteration_1.json`
