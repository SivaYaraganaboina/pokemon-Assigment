# Pokemon Mission AI - Team Project

## 🎯 Project Overview
AI system combining NLP + Computer Vision for Pokemon detection and targeting missions.

## 👥 Team Structure

### Member 1 - NLP/Text Understanding
**Owner:** Mission Instruction Parser  
**Folder:** `/nlp/`  
**Files:**
- `nlp_parser.py` - Main parser module
- `tests.py` - Unit tests for different instruction styles

### Member 2 - Computer Vision/Pokemon Detection  
**Owner:** Image Understanding  
**Folder:** `/vision/`  
**Files:**
- `detector.py` - Pokemon detection engine
- `inference.py` - Batch processing and model management
- `model/best.pt` - Trained YOLOv8 model

### Member 3 - Decision Logic & Coordinate Selection
**Owner:** Brain of the system  
**Folder:** `/logic/`  
**Files:**
- `decision.py` - Attack coordinate selection
- `matcher.py` - NLP-CV matching and safety validation

### Member 4 - Integration & Pipeline
**Owner:** System integration  
**Folder:** `/pipeline/`  
**Files:**
- `pipeline.py` - Complete system integration
- `csv_writer.py` - CSV output formatting

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/SivaYaraganaboina/pokemon-Assigment.git
cd pokemon-Assigment
pip install -r requirements.txt
```

### Run Web Interface
```bash
python app.py
# Open: http://localhost:5000
```

### Run Pipeline Demo
```bash
cd pipeline
python pipeline.py
```

### Run NLP Tests
```bash
cd nlp
python tests.py
```

## 📊 System Architecture

```
Input: "Attack Charizard, avoid Pikachu" + image
    ↓
[NLP Parser] → targets=['Charizard'], protected=['Pikachu']
    ↓
[CV Detector] → detections=[{class:'Charizard', bbox:[x1,y1,x2,y2]}]
    ↓
[Decision Logic] → attack_points=[[x,y]]
    ↓
[CSV Output] → "image_001,[[445.1,369.7]]"
```

## 🧪 Testing

### NLP Testing
```bash
cd nlp
python tests.py
```

### End-to-End Testing
```bash
cd pipeline
python pipeline.py
```

## 📁 Project Structure
```
pokemon-mission-ai/
├── nlp/
│   ├── __init__.py
│   ├── nlp_parser.py
│   └── tests.py
├── vision/
│   ├── __init__.py
│   ├── detector.py
│   ├── inference.py
│   └── model/best.pt
├── logic/
│   ├── __init__.py
│   ├── decision.py
│   └── matcher.py
├── pipeline/
│   ├── __init__.py
│   ├── pipeline.py
│   └── csv_writer.py
├── templates/
│   └── index.html
├── uploads/
├── app.py
├── requirements.txt
└── README.md
```

## 🏆 Scoring Optimization
- ✅ Always hit all targets
- ✅ Never fire extra shots  
- ✅ Never hit protected Pokemon
- ✅ One coordinate per Pokemon only

## 🔄 Git Workflow

### Branch Strategy
- `main` - Stable version
- `nlp-dev` - NLP development
- `vision-dev` - CV development  
- `logic-dev` - Decision logic development
- `pipeline-dev` - Integration development

### Development Process
```bash
git checkout -b your-feature-branch
# Make changes
git add .
git commit -m "feature: description"
git push origin your-feature-branch
# Create pull request to main
```

## 📋 Output Format
```csv
image_id,points
img_0001.png,"[[445.1,369.7],[286.5,402.1]]"
```

## 🎮 Web Interface Features
- Real-time Pokemon detection
- Visual attack point display
- NLP instruction testing
- CSV output generation

## 📞 Team Contact
- **Repository:** https://github.com/SivaYaraganaboina/pokemon-Assigment
- **Issues:** Use GitHub Issues for bug reports
- **Discussions:** Use GitHub Discussions for questions