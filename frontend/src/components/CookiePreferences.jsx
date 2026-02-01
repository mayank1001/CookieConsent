import React, { useState, useEffect } from 'react';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogFooter,
} from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { Switch } from '@/components/ui/switch';
import { Label } from '@/components/ui/label';
import { Separator } from '@/components/ui/separator';
import { useCookie } from '@/context/CookieContext';

export const CookiePreferences = () => {
  const { showPreferences, closePreferences, preferences, updatePreferences } = useCookie();
  const [localPreferences, setLocalPreferences] = useState(preferences);

  useEffect(() => {
    setLocalPreferences(preferences);
  }, [preferences, showPreferences]);

  const handleSave = () => {
    updatePreferences(localPreferences);
    closePreferences();
  };

  const handleToggle = (category) => {
    setLocalPreferences((prev) => ({
      ...prev,
      [category]: !prev[category],
    }));
  };

  return (
    <Dialog open={showPreferences} onOpenChange={closePreferences}>
      <DialogContent className="sm:max-w-[500px] font-['Manrope',sans-serif]" data-testid="cookie-preferences-modal">
        <DialogHeader>
          <DialogTitle className="text-2xl font-semibold tracking-tight" data-testid="preferences-title">
            Cookie Preferences
          </DialogTitle>
          <DialogDescription className="text-muted-foreground leading-relaxed">
            Manage your cookie preferences. Essential cookies are always enabled.
          </DialogDescription>
        </DialogHeader>

        <div className="grid gap-6 py-4">
          {/* Essential Cookies */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <Label htmlFor="essential" className="text-base font-medium" data-testid="essential-label">
                  Essential Cookies
                </Label>
                <p className="text-sm text-muted-foreground mt-1">
                  Required for the website to function properly. Cannot be disabled.
                </p>
              </div>
              <Switch
                id="essential"
                checked={true}
                disabled={true}
                className="ml-4"
                data-testid="essential-switch"
              />
            </div>
          </div>

          <Separator />

          {/* Analytics Cookies */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <Label htmlFor="analytics" className="text-base font-medium" data-testid="analytics-label">
                  Analytics Cookies
                </Label>
                <p className="text-sm text-muted-foreground mt-1">
                  Help us understand how visitors interact with our website by collecting and reporting information anonymously.
                </p>
              </div>
              <Switch
                id="analytics"
                checked={localPreferences.analytics}
                onCheckedChange={() => handleToggle('analytics')}
                className="ml-4"
                data-testid="analytics-switch"
              />
            </div>
          </div>

          <Separator />

          {/* Marketing Cookies */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <Label htmlFor="marketing" className="text-base font-medium" data-testid="marketing-label">
                  Marketing Cookies
                </Label>
                <p className="text-sm text-muted-foreground mt-1">
                  Used to track visitors across websites to display relevant ads and encourage engagement.
                </p>
              </div>
              <Switch
                id="marketing"
                checked={localPreferences.marketing}
                onCheckedChange={() => handleToggle('marketing')}
                className="ml-4"
                data-testid="marketing-switch"
              />
            </div>
          </div>
        </div>

        <DialogFooter className="gap-2">
          <Button
            variant="outline"
            onClick={closePreferences}
            className="font-medium"
            data-testid="preferences-cancel-btn"
          >
            Cancel
          </Button>
          <Button
            onClick={handleSave}
            className="font-medium"
            data-testid="preferences-save-btn"
          >
            Save Preferences
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
};
