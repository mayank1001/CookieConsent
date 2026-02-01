import React, { createContext, useContext, useState, useEffect } from 'react';

const CookieContext = createContext();

export const useCookie = () => {
  const context = useContext(CookieContext);
  if (!context) {
    throw new Error('useCookie must be used within a CookieProvider');
  }
  return context;
};

const COOKIE_CONSENT_KEY = 'daphub_cookie_consent';

export const CookieProvider = ({ children }) => {
  const [showBanner, setShowBanner] = useState(false);
  const [showPreferences, setShowPreferences] = useState(false);
  const [preferences, setPreferences] = useState({
    essential: true,
    analytics: false,
    marketing: false,
  });
  const [consentGiven, setConsentGiven] = useState(false);

  useEffect(() => {
    const savedConsent = localStorage.getItem(COOKIE_CONSENT_KEY);
    if (savedConsent) {
      try {
        const parsed = JSON.parse(savedConsent);
        setPreferences(parsed.preferences);
        setConsentGiven(true);
        setShowBanner(false);
      } catch (e) {
        setShowBanner(true);
      }
    } else {
      setTimeout(() => setShowBanner(true), 1000);
    }
  }, []);

  const saveConsent = (newPreferences) => {
    const consentData = {
      preferences: newPreferences,
      timestamp: new Date().toISOString(),
    };
    localStorage.setItem(COOKIE_CONSENT_KEY, JSON.stringify(consentData));
    setPreferences(newPreferences);
    setConsentGiven(true);
    setShowBanner(false);
  };

  const acceptAll = () => {
    saveConsent({
      essential: true,
      analytics: true,
      marketing: true,
    });
  };

  const rejectAll = () => {
    saveConsent({
      essential: true,
      analytics: false,
      marketing: false,
    });
  };

  const updatePreferences = (newPreferences) => {
    saveConsent({
      essential: true,
      ...newPreferences,
    });
  };

  const openPreferences = () => {
    setShowPreferences(true);
  };

  const closePreferences = () => {
    setShowPreferences(false);
  };

  return (
    <CookieContext.Provider
      value={{
        showBanner,
        setShowBanner,
        showPreferences,
        openPreferences,
        closePreferences,
        preferences,
        acceptAll,
        rejectAll,
        updatePreferences,
        consentGiven,
      }}
    >
      {children}
    </CookieContext.Provider>
  );
};
