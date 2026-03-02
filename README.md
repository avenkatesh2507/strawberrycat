#  Kawaii Strawberry Cat Widget

A cute desktop pet widget featuring an animated strawberry cat that lives on your screen! This adorable companion moves side to side and has an energy system to keep you engaged.

##  Features

- **Animated GIF Display**: Displays an animated strawberry cat gif (100x100px)
- **Autonomous Movement**: Cat moves side-to-side automatically in random intervals
- **Energy System**: 
  - Energy starts at 100 and decreases over time
  - Auto-feeds when energy drops below 50
  - Manual feeding increases energy by 10 points
- **Always on Top**: Stays visible above other windows
- **Draggable Window**: Click and drag anywhere on the widget to move it around
- **Kawaii Aesthetic**: Cute peach background color (#F5E9DA)
- **Compact Size**: Small 340x220 pixel window that doesn't take up much screen space

## 🛠️ Requirements

- Python 3.6+
- `tkinter` (usually comes with Python)
- `Pillow` (PIL) for image processing

##  Installation

1. Clone this repository or download the files
2. Install required dependencies:
```bash
pip install Pillow
```
3. Make sure you have `strawberrycat.gif` in the same directory as `wid.py`

##  Usage

Run the widget:
```bash
python3 wid.py
```

### Controls:
- **Click and Drag**: Move the entire widget window around your screen
- **Feed Me Button**: Click to increase your pet's energy by 10 points
- The cat will automatically move side-to-side and manage its own energy

## 📁 File Structure

```
Widget/
├── wid.py              # Main widget application
├── strawberrycat.gif   # Animated cat sprite
└── README.md          # This documentation
```

##  Customization

You can easily customize various aspects of the widget by modifying `wid.py`:

- **Movement Speed**: Change the `speed` variable (default: 3)
- **Animation Speed**: Adjust the timing in `root.after(100, animate)` (default: 100ms)
- **Window Size**: Modify `root.geometry("340x220+500+300")`
- **Colors**: Update the background color `#F5E9DA` or button colors
- **Energy System**: Adjust energy decrease rates and feeding amounts

## Technical Details

- **Framework**: Built with Python's tkinter for cross-platform compatibility
- **Image Processing**: Uses Pillow (PIL) for GIF frame extraction and resizing
- **Animation**: Custom frame-by-frame animation system for smooth GIF playback
- **Movement**: Smooth side-to-side movement with boundary detection
- **Energy Logic**: Automatic energy management with manual feeding override

## Troubleshooting

**Widget not visible?**
- Make sure the window positioning is correct for your screen resolution
- Check that `strawberrycat.gif` exists in the same directory

**GIF not animating?**
- Ensure Pillow is properly installed: `pip install --upgrade Pillow`
- Verify the GIF file is not corrupted

**Performance issues?**
- The widget is optimized for minimal resource usage
- Movement and animation timers can be adjusted for slower systems

## Future Enhancements

- Multiple pet types and skins
- Sound effects and music
- More interactive features (games, tricks)
- Customizable movement patterns
- Day/night cycle
- Pet mood system

## License

This project is open source. Feel free to modify and share!

## Contributing

Feel free to submit issues, feature requests, or pull requests to make this kawaii pet even cuter!

---
