import React from 'react';
import { Button } from '@/components/ui/button';
import { useCookie } from '@/context/CookieContext';
import { Settings } from 'lucide-react';

export const CookieSettingsButton = () => {
  const { openPreferences, consentGiven } = useCookie();

  if (!consentGiven) return null;

  return (
    <Button
      variant="outline"
      size="sm"
      onClick={openPreferences}
      className="fixed bottom-4 right-4 z-[9999] shadow-lg"
      data-testid="cookie-settings-button"
      title="Cookie Settings"
    >
      <Settings className="h-4 w-4 mr-2" />
      Cookie Settings
    </Button>
  );
};
