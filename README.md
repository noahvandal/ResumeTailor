# Resume Tailor

Automatically tailor your resume to specific job descriptions using DSPy and Groq AI.

## Features

- 🎯 **Smart Tailoring**: Uses DSPy with Chain of Thought reasoning to intelligently rewrite resume sections
- 📝 **Multiple Signatures**: Separate DSPy signatures for different resume sections (summary, experience, skills, projects)
- ⚡ **Groq-Powered**: Uses Groq's lightning-fast inference for natural, human-like resume adaptations
- 🎨 **Professional HTML Output**: Generates clean, modern HTML resumes
- ✅ **Truthful**: Only reframes and emphasizes existing experience - never fabricates

## How It Works

The system takes your existing experience (stored in `experience.json`) and a job description, then:

1. **Analyzes** the job description to identify key requirements
2. **Tailors** your professional summary to emphasize relevant experience
3. **Rewrites** work experience bullets to highlight job-relevant achievements
4. **Prioritizes** skills based on job requirements
5. **Adjusts** project descriptions to emphasize relevant technologies
6. **Generates** a polished HTML resume optimized for the target role

All while using Chain of Thought reasoning to ensure high-quality, human-like output.

## Setup

### 1. Install UV (if not already installed)

UV is a fast Python package manager. Install it:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Or see [UV installation docs](https://docs.astral.sh/uv/getting-started/installation/) for other methods.

### 2. Create Virtual Environment and Install Dependencies

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

Or use UV's sync feature if using pyproject.toml:

```bash
uv sync
```

### 3. Get Groq API Key

You'll need an API key from Groq. Sign up at [console.groq.com](https://console.groq.com/) and get your API key.

### 4. Set Environment Variable

```bash
export GROQ_API_KEY="your-groq-api-key-here"
```

Or add it to your `~/.bashrc` or `~/.zshrc`:

```bash
echo 'export GROQ_API_KEY="your-groq-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### 5. Fill Out Your Experience

Edit `experience.json` with your actual resume information:

```bash
# Open in your favorite editor
nano experience.json
# or
code experience.json
```

Fill in all sections:
- Personal information
- Professional summary
- Work experience (companies, roles, dates, responsibilities)
- Skills (languages, frameworks, tools)
- Education
- Projects (optional)
- Certifications (optional)

## Usage

### Basic Usage

Create a text file with the job description:

```bash
uv run tailor_resume.py job_description.txt
```

Or if your virtual environment is activated:

```bash
python tailor_resume.py job_description.txt
```

### Using Direct Text

Pass the job description directly:

```bash
uv run tailor_resume.py --text "We are looking for a Senior Python Developer with experience in Django..."
```

### Output

The script will generate `tailored_resume.html` in the current directory. Open it in your browser:

```bash
open tailored_resume.html  # macOS
xdg-open tailored_resume.html  # Linux
start tailored_resume.html  # Windows
```

## File Structure

```
ResumeTailor/
├── experience.json          # Your resume data (fill this out!)
├── resume_template.html     # HTML template for output
├── resume_signatures.py     # DSPy signatures for each section
├── tailor_resume.py         # Main script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## DSPy Signatures

The system uses four main signatures with Chain of Thought:

1. **TailorProfessionalSummaryCoT**: Rewrites your professional summary
2. **TailorWorkExperienceBulletCoT**: Tailors each work experience bullet point
3. **TailorSkillsCoT**: Prioritizes skills based on job requirements
4. **TailorProjectDescriptionCoT**: Adjusts project descriptions and highlights

Each signature uses CoT for better reasoning and more natural output.

## Tips for Best Results

1. **Be Detailed in experience.json**: The more context you provide, the better the tailoring
2. **Include Metrics**: Quantify achievements when possible (e.g., "improved performance by 30%")
3. **Keep Original Content Strong**: The tool reframes existing content - start with good bullets
4. **Review Output**: Always review and edit the generated resume before using it
5. **Iterate**: Try different phrasings in your experience.json if results aren't optimal

## Customization

### Change the LLM Model

Edit `tailor_resume.py` in the `setup_groq_llm` function (around line 215):

```python
# Available Groq models:
# - deepseek-r1-distill-llama-70b (default - OpenAI GPT OSS 120B)
# - llama-3.1-70b-versatile
# - llama-3.1-8b-instant
# - mixtral-8x7b-32768
# - gemma2-9b-it

groq_lm = dspy.LM(
    model="groq/deepseek-r1-distill-llama-70b",  # Change model here
    api_key=api_key,
    max_tokens=2000,
)
```

### Modify HTML Template

Edit `resume_template.html` to change styling, layout, or structure. It uses Jinja2 templating.

### Add New Signatures

Create new signatures in `resume_signatures.py` and integrate them in `tailor_resume.py`.

## Troubleshooting

### "Groq API key not found"

Make sure you've set the `GROQ_API_KEY` environment variable:

```bash
export GROQ_API_KEY="your-key-here"
```

### "Could not parse prioritized skills"

The skills section will fall back to original order. Check Groq API status and retry.

### Rate Limiting

If you hit rate limits, the script will need to be modified to add retry logic or delays between calls.

## License

MIT License - feel free to modify and use as needed.

## Contributing

This is a personal tool, but feel free to fork and customize for your needs!
