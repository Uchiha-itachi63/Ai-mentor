# AI Mentor — mobile-first Python/AI-ML learning coach

This is a starter Android app project built with Python + Kivy. It includes:
- A beginner Python lesson path
- Daily mission and XP system
- Lesson completion progress saved locally
- Notes saved on the device
- Low-energy mode
- Prepared mentor coaching for boredom, sleepiness, confusion, and missed days
- Offline-first operation

## Important honesty note
The mentor screen uses prepared coaching responses. It is **not** a live LLM and does not claim to have a real engineer's work history. A live AI mentor requires an AI provider/API, internet access, and potentially paid usage. This starter intentionally avoids hidden API costs.

## Build an APK using GitHub Actions (phone-friendly route)
You do not need to compile on your phone.

1. Create a free GitHub account at https://github.com/
2. In GitHub, create a new **public** repository named `ai-mentor`.
3. Upload all files from this folder, including the hidden `.github` folder.
4. Open the repository's **Actions** tab.
5. Enable Actions if GitHub asks.
6. The workflow named **Build Android APK** should run after upload. If it doesn't, choose it and tap **Run workflow**.
7. Wait for the workflow to finish successfully.
8. Open the completed workflow run, scroll to **Artifacts**, and download `ai-mentor-debug-apk`.
9. Extract the downloaded ZIP on your phone. Tap the `.apk` file to install it. Android may ask you to allow installs from that source.

If the build fails, open the Actions run and inspect the first red error. Build environments can change; share the error text and I can help fix it.

## Use it
- Install and open the app.
- Start with the first lesson.
- Use Google Colab in your phone browser to run Python: https://colab.research.google.com/
- Mark lessons complete only after you try the challenge.
- On low-energy days, use the 5-minute reset. If you are genuinely sleepy, rest.

## Current limitations
- The first release contains a 7-lesson Python starter sequence, not the full 9–15 month curriculum.
- No account sync, notifications, cloud backup, live AI chat, or in-app Python execution yet.
- Progress is stored locally and may be lost if you uninstall the app.
- Debug APK is suitable for personal testing, not Play Store publishing.

## Next upgrades
A future version can add the complete curriculum, spaced repetition, project milestones, reminders, a code runner, voice lessons, and optional AI API integration.
