# 🌐 Web Version Setup

## Playing the Game

### 🎮 Play Online
Visit: **https://jamshou.github.io/GenAI-SnakeGame/**

Works on:
- 📱 iPhone/iPad (Safari)
- 🤖 Android phones/tablets
- 💻 Desktop browsers (Chrome, Firefox, Edge, Safari)

### Controls
- **Desktop**: Arrow keys (↑ ↓ ← →)
- **Mobile/Touch**: On-screen arrow buttons in bottom-right corner
- **Volume**: Toggle on start screen

## Technical Details

### How It Works
This web version uses:
- **Pygbag**: Converts Pygame to WebAssembly (WASM)
- **Emscripten**: Python interpreter running in the browser
- **GitHub Pages**: Free hosting

### Files Added for Web Support
- `index.html` - Web interface and game loader
- `.github/workflows/deploy-web.yml` - Automatic deployment
- Modified `snake_game.py` with:
  - Async/await support for web
  - Touch controls for mobile
  - Platform detection
  - Music graceful degradation for web

### Local Testing

To test the web version locally:

```bash
# Install pygbag
pip install pygbag

# Run local web server
pygbag .

# Open browser to http://localhost:8000
```

### Deployment

The game automatically deploys to GitHub Pages when you push to the `iOS-support` or `main` branch.

Manual deployment:
1. Go to repository → Actions
2. Run "Deploy Web Version to GitHub Pages" workflow
3. Wait for build to complete
4. Visit the GitHub Pages URL

### Known Limitations (Web Version)
- No background music (music files don't work in Pygbag yet)
- Slightly slower performance than native
- Some browsers may have input lag
- First load can take 10-15 seconds

### Browser Compatibility
- ✅ Chrome/Edge (best performance)
- ✅ Firefox
- ✅ Safari (desktop & mobile)
- ✅ Samsung Internet (Android)

### Mobile Tips
- Works best in landscape orientation for larger screen
- Add to home screen for app-like experience
- Make sure touch targets are visible (on-screen buttons)

## Troubleshooting

**Game won't load?**
- Check browser console for errors
- Try clearing cache
- Make sure JavaScript is enabled

**Controls not working?**
- Try clicking/tapping the game canvas first
- On mobile, use the on-screen buttons

**Performance issues?**
- Close other browser tabs
- Try a different browser (Chrome recommended)
- Desktop will always be faster than mobile

## Future Enhancements
- [ ] Sound effects (when Pygbag supports it better)
- [ ] Touch swipe controls
- [ ] Responsive canvas sizing
- [ ] PWA (Progressive Web App) support
- [ ] Offline mode
