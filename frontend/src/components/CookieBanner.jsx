import React from 'react';
import { Button } from '@/components/ui/button';
import { useCookie } from '@/context/CookieContext';

export const CookieBanner = () => {
  const { showBanner, acceptAll, rejectAll, openPreferences } = useCookie();

  if (!showBanner) return null;

  return (
    <div
      className="fixed bottom-0 left-0 right-0 z-[9999] animate-in slide-in-from-bottom-full duration-500 ease-out"
      data-testid="cookie-banner"
    >
      <div className="bg-background/95 backdrop-blur-md border-t border-border shadow-[0_-4px_24px_rgba(0,0,0,0.05)]">
        <div className="max-w-7xl mx-auto p-6 md:p-8">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
            {/* Content */}
            <div className="flex-1 space-y-2 font-['Manrope',sans-serif]">
              <h3 className="text-lg font-semibold tracking-tight text-foreground" data-testid="banner-title">
                Your Privacy is Our Priority
              </h3>
              <p className="text-sm text-muted-foreground leading-relaxed max-w-2xl" data-testid="banner-description">
                We use cookies to enhance your browsing experience, analyze site traffic, and personalize content. 
                By clicking "Accept All", you consent to our use of cookies.{' '}
                <button
                  onClick={openPreferences}
                  className="underline hover:text-foreground transition-colors"
                  data-testid="banner-learn-more-link"
                >
                  Manage preferences
                </button>
              </p>
            </div>

            {/* Actions */}
            <div className="flex flex-wrap items-center gap-3 w-full md:w-auto">
              <Button
                variant="outline"
                onClick={rejectAll}
                className="font-medium tracking-wide text-xs uppercase flex-1 md:flex-initial"
                data-testid="banner-reject-all-btn"
              >
                Reject All
              </Button>
              <Button
                variant="ghost"
                onClick={openPreferences}
                className="font-medium tracking-wide text-xs uppercase flex-1 md:flex-initial"
                data-testid="banner-manage-btn"
              >
                Manage
              </Button>
              <Button
                onClick={acceptAll}
                className="font-medium tracking-wide text-xs uppercase flex-1 md:flex-initial bg-primary text-primary-foreground hover:bg-primary/90"
                data-testid="banner-accept-all-btn"
              >
                Accept All
              </Button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
