# 🏴‍☠️ Straw Hat AI Crew - Console Edition

![Straw Hat AI Crew](./Thumbnail.png)

A fun console chat application where you can interact with AI-powered One Piece characters! Each Straw Hat Pirates crew member has their own Gemini-powered AI agent with unique personalities and specialties.

## ✨ Features

- **🤖 Gemini-Powered Characters**: Each crew member has their own AI agent powered by Google Gemini 2.5 Flash
- **🧠 Smart Routing**: Automatically selects the best crew member based on your question
- **💭 Character Memory**: Agents remember previous conversations for better context
- **⌨️ Animated Typing**: Realistic typewriter effects for immersive conversations
- **🎭 Authentic Personalities**: Each character stays true to their One Piece personality
- **🚀 Modular Design**: Clean, organized codebase with separate modules

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install pydantic-ai[google] pydantic python-dotenv
```

### 2. Get Google API Key
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file:
```bash
GOOGLE_API_KEY=your-google-api-key-here
```

### 3. Run the App
```bash
python main.py
```

## 🧭 Meet Your AI Crew

The app uses **PydanticAI** with **Google Gemini 2.5 Flash** to power each character:

- **⚔️ Zoro** - *Swordsman*: Math, calculations, problem-solving, and combat strategies
- **🧭 Nami** - *Navigator*: Planning, strategy, organization, and money management
- **📚 Robin** - *Archaeologist*: History, research, analysis, and ancient knowledge
- **🎯 Usopp** - *Sniper*: Stories, jokes, creative entertainment, and inventions
- **👨‍🍳 Sanji** - *Chef*: Cooking advice, recipes, nutrition, and food suggestions

## 🎮 Fun Prompts to Try

### ⚔️ **Challenge Zoro's Math Skills**
```
What's the square root of 144?
Calculate 25 * 4 + 10
Solve this equation: 3x + 7 = 22
If I have 50 berries and spend 15, then earn 30 more, how much do I have?
Help me figure out percentages: what's 25% of 80?
```

### 🧭 **Get Nami's Strategic Advice**
```
Plan my study schedule for this week
What's the best strategy for learning Python programming?
Help me organize a birthday party on a budget
How should I manage my monthly expenses?
Create a workout plan for beginners
```

### 📚 **Explore History with Robin**
```
Tell me about ancient Egypt and the pyramids
What happened after World War II?
Explain the Renaissance period
What were the major events of the 1960s?
Tell me about the history of pirates
```

### 🎯 **Enjoy Usopp's Wild Tales**
```
Tell me a funny adventure story
Make up a tale about brave pirates
Tell me a joke about navigators
Create a story about a legendary treasure hunt
Tell me about one of your "8,000 followers"
```

### 👨‍🍳 **Get Sanji's Culinary Wisdom**
```
What should I cook for dinner tonight?
Give me a recipe for pasta with seafood
How do I make the perfect fried rice?
What's a romantic meal I can cook for someone special?
Suggest a healthy breakfast recipe
```

### 🏴‍☠️ **Character Interaction Prompts**
```
What would happen if Zoro tried to cook?
Tell me about your captain Luffy
What's the most dangerous adventure you've been on?
How do you feel about the other crew members?
What's your dream for the future?
```

### 🎭 **Personality Testing**
```
Zoro, admit you get lost sometimes!
Nami, what's more important: money or friendship?
Robin, tell me something dark and mysterious
Usopp, what's your greatest fear?
Sanji, what's the secret ingredient in all your dishes?
```

## 🎯 Console Commands

- `/help` - Show available commands and usage tips
- `/crew` - Display detailed information about all crew members
- `/stats` - View conversation statistics
- `/clear` - Clear conversation history
- `/quit` - Exit the adventure

## 📁 Project Structure

```
📦 straw-hat-ai-crew/
├── 🐍 main.py          # Entry point - launches console interface
├── ⚙️ config.py        # Crew configurations and app settings
├── 📋 models.py        # Pydantic data models
├── 🤖 ai_crew.py       # Core AI functionality and agent management
├── 💻 console.py       # Terminal interface and console utilities
├── 🔧 utils.py         # Helper functions and utilities
├── 🔐 .env            # Environment variables (your API key)
└── 📖 README.md       # This file
```

## 🎭 Character Personalities

Each AI agent is trained with specific personality traits:

- **⚔️ Zoro**: Direct swordsman who gets lost but never admits it. Loves challenges and cutting through problems.
- **🧭 Nami**: Smart navigator who loves money and making plans. Practical and efficient in everything.
- **📚 Robin**: Intellectual archaeologist with dark humor. Fascinated by history and ancient knowledge.
- **🎯 Usopp**: Creative storyteller who exaggerates everything. Cowardly but inventive and entertaining.
- **👨‍🍳 Sanji**: Passionate chef who puts love into everything. Romantic and sophisticated about food.

## 🛠️ Technical Features

- **Modular Architecture**: Clean separation of concerns across multiple files
- **Smart Agent Selection**: Keyword-based routing to the most appropriate character
- **Context Awareness**: Agents remember recent conversation history
- **Error Handling**: Graceful fallbacks and informative error messages
- **Environment Configuration**: Secure API key management with `.env` files
- **Type Safety**: Full Pydantic model validation and type hints

## 📝 Requirements

- **Python 3.8+**
- **pydantic-ai[google]** - For Google Gemini integration
- **pydantic** - For data validation and models
- **python-dotenv** - For environment variable management
- **Google API key** - For Gemini AI features

## 🔧 Troubleshooting

### Common Issues:

1. **"Missing required dependencies"**
   ```bash
   pip install pydantic-ai[google] pydantic python-dotenv
   ```

2. **"GOOGLE_API_KEY not set"**
   - Create `.env` file with your API key
   - Get key from https://aistudio.google.com/app/apikey

3. **Agent routing issues**
   - Try more specific keywords in your questions
   - Check the routing rules in `ai_crew.py`

## 🎮 Usage Tips

1. **🎯 Be Specific**: The more specific your question, the better the agent selection
2. **🔄 Try Different Topics**: Each character excels in different areas
3. **💬 Have Conversations**: The AI remembers context from recent messages
4. **🎭 Enjoy the Personalities**: Each character stays true to their One Piece personality!
5. **🔍 Experiment**: Try edge cases and see how characters handle unexpected questions

## 🚀 Future Enhancements

- 🖼️ **Multimodal Support**: Add image analysis capabilities
- 🌐 **Web Interface**: Browser-based chat interface
- 💾 **Persistent Memory**: Save conversation history between sessions
- 🎵 **Voice Integration**: Text-to-speech for character responses
- 🎨 **Character Avatars**: Visual representations of crew members

## 🏴‍☠️ Join the Adventure!

Set sail with the Straw Hat crew and experience AI-powered conversations like never before! Each interaction is unique, and the crew's personalities make every conversation feel authentic to the One Piece universe.

**Ready to begin your Grand Line adventure? Run `python main.py` and start chatting!** ⚓

---

*Made with ❤️ for One Piece fans and AI enthusiasts*