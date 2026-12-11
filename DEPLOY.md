# Charades scoreboard: deploy and test

## Deploy (your laptop, ~5 min)
1. Install Node.js if `node -v` fails: https://nodejs.org (LTS)
2. Run:
   ```
   git clone -b ccr-7a9d075d-2e925z https://github.com/SanskarGosavi2003/agent-poc-project.git
   cd agent-poc-project
   npm i -g firebase-tools
   firebase login                       # browser opens, sign in with gosavisanskar@gmail.com
   firebase deploy --only hosting,database
   ```
3. It should print `Hosting URL: https://anniversary-d8030.web.app`.

## Test (phone A = you logged in, phone B = not logged in)
1. B shows "● Live", no controls.
2. A: Moderator login → controls + "Editing as ...".
3. A: Start before picking a team → "Pick which team starts first". Tap Santosh starts → Santosh card glows on both. Team buttons disappear once the timer starts.
4. A: Start → clocks match on both, bulbs chase. Stop/Start resumes.
5. Guessed at ~0:30 = +10, ~1:30 = +7, ~2:30 = +5, after 3:00 = 0. Timer resets and the turn passes to the other team after each.
6. Spin for a movie on A → wheel spins, lands on a movie, shows title + stars. B never sees it. Spin again in the same turn → warning "Respinning counts as a swap…", OK takes −1. Swap −1 button → -1, timer keeps running, wheel reopens with a free spin. Spin before a team is picked → "Pick which team starts first". After a spin, A shows "THIS TURN'S MOVIE" card (Hide/Show); it disappears when the turn ends. B never shows it.
7. Undo last → entry gone on both, turn goes back to that team.
8. Winner = fewest turns to 50. If the first team hits 50, the other gets one last turn ("... gets one last turn to match it"). If both reach it in the same number of turns, the target rises by 10. Once decided: winner banner on both, score buttons grey out.
9. New game → 0–0 on both. Do this last so the real game starts clean.

## If something fails
- Login popup error "unauthorized domain": Firebase console → Authentication → Settings → Authorized domains → add `anniversary-d8030.web.app`.
- "Not saved: permission denied": you're signed in with a different Google account; Sign out and log in with the editor Gmail.
- Deploy error about Realtime Database: open Firebase console → Realtime Database once to confirm it exists, then rerun deploy.
