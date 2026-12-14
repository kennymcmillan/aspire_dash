/* Dark mode is OFF in every Aspire app (Kenny 2026-12-14). Every app on posit.aspire.qa
   shares one origin, so the old saved 'aspire-dark-mode' turned dark on in apps whose
   cards don't support it (white text on white badges and pills). This clears the class
   and the saved key, which also fixes apps still on an older aspire_dash. */
document.documentElement.classList.remove('dark');
try { localStorage.removeItem('aspire-dark-mode'); } catch (e) { /* storage blocked */ }
