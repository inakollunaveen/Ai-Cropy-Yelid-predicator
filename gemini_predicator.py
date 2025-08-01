import os
import re
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

# Load Gemini Pro model
model = genai.GenerativeModel("gemini-1.5-pro")

def clean_response(text):
    """
    Cleans raw Gemini output by removing markdown symbols and excessive spacing.
    """
    text = re.sub(r'#+\s*', '', text)  # Remove headings like ### or ##
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)  # Remove **bold**
    text = re.sub(r'_(.*?)_', r'\1', text)  # Remove _italic_
    text = re.sub(r'\n{3,}', '\n\n', text)  # Normalize line spacing
    return text.strip()

def generate_crop_plan(crop, soil, location, water, duration, land_area):
    try:
        prompt = f"""
You are an experienced agricultural AI advisor specializing in crop planning and farm optimization.

Input Details:
- Crop Type: {crop}
- Soil Type: {soil}
- Location: {location}
- Water Resource Level: {water}
- Crop Duration: {duration} days
- Land Area: {land_area} acres

Generate a detailed and step-by-step crop cultivation plan based on these conditions. Use only plain, clear language with no markdown symbols (no **, ##, etc.). Structure the response with spacing between sections.

Include the following sections:

1. Feasibility Check:
   Evaluate if the crop is suitable for the given soil, location, water level, and time duration.

2. Seed Recommendation:
   Recommend the ideal seed variety and specify how much seed is needed for {land_area} acres.

3. Soil Preparation:
   Explain the steps for soil preparation including any amendments or plowing techniques.

4. Water Management:
   Provide a weekly irrigation schedule and estimate total water requirements per week.

5. Fertilizer Plan:
   Suggest types of fertilizers, usage timings, and estimated quantity based on {land_area} acres.

6. Pest and Disease Management:
   Identify common pests and diseases for this crop and suggest effective control and prevention methods.

7. Yield Estimation:
   Provide a range of expected yield for {land_area} acres under average conditions.
8. **Day-Wise Crop Calendar**:
   Create a week-by-week or phase-wise plan from Day 1 to Day {duration}.
   For each period, include activities such as:
   - Sowing
   - Irrigation
   - Fertilizer application
   - Weed control
   - Pest/Disease monitoring
   - Flowering/Fruiting stage
   - Harvesting preparation
   Mention the approximate day/week for each activity, and clearly structure it for ease of understanding.

Use clear, simple language that even a beginner farmer can follow.
9. Harvesting and Storage:
   Share best practices for harvesting and storing the crop to reduce post-harvest losses.
"""
        response = model.generate_content(prompt)
        raw_text = response.text
        return clean_response(raw_text)

    except Exception as e:
        return f"❌ Gemini API error: {e}"
