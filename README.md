# 🐍 Retro Snake Game - Synthwave Edition

> **A modern twist on the classic Snake game with retro 1980s arcade aesthetics, dynamic power-ups, and escalating challenges.**

## 🎮 About This Game

Experience Snake like never before! This isn't your typical Snake game—it features a stunning **neon synthwave aesthetic** with glowing effects, pulsing animations, and a dark retro grid backdrop. Challenge yourself with time-based power-ups and increasingly dangerous obstacles as the game progresses.

### ✨ Key Features

#### 🎨 Visual Experience
- **Retro 1980s Arcade Style**: Neon purple, magenta, and cyan color palette
- **Dynamic Glow Effects**: All game elements pulse and glow with synthwave energy
- **Pixelated Perfection**: Sharp, clean pixel art style with smooth animations
- **Grid Background**: Classic arcade grid with subtle lighting

#### 🍎 Special Food System
- **Pink Food** (Regular): Appears continuously
  - +1 segment growth
  - +10 points
  
- **Green Power Food** (Special): Spawns every 30 seconds
  - +3 segments growth
  - +100 points bonus
  - Extra bright glow effect to stand out

#### ⚠️ Dynamic Obstacles
- **Red Spikes**: Spawn every 60 seconds and stay permanently
  - Instant game over on contact
  - Accumulate over time for increasing difficulty
  - Distinctive X-pattern design with danger glow
  - Forces strategic navigation as the board fills up

#### 🎵 Audio Experience
- **Looping Background Music**: Arcade-style soundtrack during gameplay
- **Game Over Theme**: Special music when you lose
- **Volume Toggle**: Mute/unmute with the volume icon on the start screen
- All music generated using [Suno AI](https://www.suno.ai) (uncopyrighted)

#### 🎯 Game Mechanics
- **Screen Wrapping**: Snake seamlessly wraps around screen edges
- **Progressive Difficulty**: More spikes appear as you survive longer
- **Collision Detection**: Snake dies when hitting itself or red spikes
- **Real-time Score Display**: Track your progress with glowing score text
- **Start & Game Over Screens**: Polished UI with neon buttons

## 🚀 Installation & Play

### Option 1: Play in Browser (Works on ANY device - No download!)

**🎮 [PLAY NOW](https://jamshou.github.io/GenAI-SnakeGame/) 🎮**

Works on:
- 📱 iPhone, iPad, Android phones/tablets
- 💻 Desktop (Windows, Mac, Linux)
- 🌐 Any modern browser

### Option 2: Download Windows Executable (Windows only)

1. Go to [Releases](https://github.com/JamShou/GenAI-SnakeGame/releases)
2. Download `SnakeGame.exe`
3. Double-click to play!

### Option 3: Run from Source

1. **Clone the repository**
   ```bash
   git clone https://github.com/JamShou/GenAI-SnakeGame.git
   cd GenAI-SnakeGame
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows PowerShell
   .\venv\Scripts\Activate.ps1
   
   # Windows Command Prompt
   venv\Scripts\activate.bat
   
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 How to Play

### If playing in browser:
- Click the **[Play Now](https://jamshou.github.io/GenAI-SnakeGame/)** link above
- Game loads in 10-15 seconds
- Works on mobile and desktop!

### If using Windows executable:
- Simply double-click `SnakeGame.exe`

### If running from source:
```bash
python snake_game.py
```

## 🕹️ Controls

- **💻 Desktop**: 
  - Arrow Keys (↑ ↓ ← →) to control snake direction
  - Mouse to click buttons
  
- **📱 Mobile/Touch**: 
  - On-screen arrow buttons (bottom-right corner)
  - Tap to interact with menus

- **🔊 Volume**: Toggle music on/off on start screen
- **🎯 Start Button**: Begin game
- **🔄 Try Again Button**: Restart after game over

## 🎯 Objective

- Eat pink food to grow and score points
- Catch special green food for bonus points and rapid growth
- Avoid red spikes that spawn over time
- Don't collide with your own tail
- Survive as long as possible for the highest score!

## 🎯 Scoring System

| Item | Points | Growth |
|------|--------|--------|
| Pink Food (Regular) | +10 | +1 segment |
| Green Food (Special) | +100 | +3 segments |

## ⏱️ Time-Based Events

- **Every 30 seconds**: Green special food spawns
- **Every 60 seconds**: New red spike spawns permanently

## 🤖 AI-Generated Game

This game was created **entirely using AI tools**:

- **🛠️ Development Environment**: [Cursor](https://cursor.com) - AI-powered code editor
- **🧠 AI Model**: [Claude Sonnet 4.5](https://www.anthropic.com) - For code generation and game logic
- **🎵 Music Generation**: [Suno AI](https://www.suno.ai) - For background music and sound effects

*Every line of code, visual design, game mechanics, and audio was generated through AI collaboration.*

## 📋 Requirements

- Python 3.7+
- Pygame 2.5.0+
- NumPy 1.20.0+

See `requirements.txt` for full dependency list.

## 🎨 Color Palette

- **Background**: Dark Navy (`#050514`)
- **Neon Purple**: `#FF00FF`
- **Neon Pink**: `#FF1493`
- **Neon Cyan**: `#00FFFF`
- **Neon Green**: `#00FF00` (Special food)
- **Neon Red**: `#FF0000` (Danger spikes)

## 📁 Project Structure

```
GenAI-SnakeGame/
├── snake_game.py                    # Main game logic and rendering
├── game_music.py                    # Music management system
├── music.mp3                        # Background gameplay music
├── game_over.mp3                    # Game over theme
├── index.html                       # Web version interface
├── requirements.txt                 # Python dependencies
├── build_exe.bat                    # Build script for .exe
├── .github/workflows/deploy-web.yml # Auto-deploy to web
├── .gitignore                       # Git ignore rules
├── README.md                        # This file
└── README_WEB.md                    # Web version details
```

## 🔧 Building Your Own Executable

Want to create your own `.exe` file? Follow these steps:

1. **Install PyInstaller**
   ```bash
   pip install pyinstaller
   ```

2. **Run the build script** (easiest method)
   ```bash
   build_exe.bat
   ```

3. **Or build manually** with custom options:
   ```bash
   pyinstaller --onefile --windowed ^
       --add-data "music.mp3;." ^
       --add-data "game_over.mp3;." ^
       --add-data "game_music.py;." ^
       --name "SnakeGame" ^
       snake_game.py
   ```

4. **Find your executable**
   - Located in: `dist/SnakeGame.exe`
   - This file can be shared and run on any Windows PC without Python installed!

### Build Options Explained:
- `--onefile`: Bundle everything into a single .exe
- `--windowed`: Hide the console window (game only)
- `--add-data`: Include music files and modules
- `--name`: Name of the output executable

### Distribution Tips:
- The `.exe` file is standalone and portable
- Share just the single `SnakeGame.exe` file
- No Python installation needed on target computer
- Exe size will be ~30-50 MB (includes Python + libraries)

## 🌐 Web Version Details

The game is also available as a **web version** that works on any device with a browser!

### Features:
- ✅ No download required
- ✅ Works on iPhone, Android, desktop
- ✅ Touch controls for mobile
- ✅ Automatic deployment via GitHub Actions
- ⚠️ Note: Background music not available in web version (Pygbag limitation)

### How Web Version Works:
- Built with **Pygbag** (Pygame to WebAssembly)
- Hosted on **GitHub Pages** (free)
- Auto-deploys when you push code
- See `README_WEB.md` for technical details

### Local Testing:
```bash
pip install pygbag
pygbag .
# Visit http://localhost:8000
```

## 🎮 Gameplay Tips

1. **Early Game**: Focus on eating pink food to build length
2. **Special Food**: Always prioritize green food when it appears (high reward!)
3. **Spike Management**: After the first minute, plan your movements around spikes
4. **Use the Edges**: Screen wrapping can help you escape tight situations
5. **Long Game Strategy**: As spikes accumulate, keep moving and avoid getting trapped

## 🌟 Future Enhancement Ideas

- Difficulty levels (speed adjustment)
- High score persistence
- Sound effects for food collection
- Power-ups (speed boost, invincibility, etc.)
- Multiplayer mode
- Mobile controls

## 📄 License

This project and its music are uncopyrighted and free to use.

---

**Enjoy the game! 🎮✨**

*Made with AI • Powered by Cursor, Claude Sonnet 4.5, and Suno*
