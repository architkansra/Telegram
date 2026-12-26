# Earning motivation design

# Designing Motivation for Earning Systems  

I begin by mapping the user journey in a Figma file, breaking the process into three core phases: discovery, action, and reward. Each phase receives a distinct visual hierarchy that guides the eye toward the next step.  

**Step 1 – Define the measurable goal**  
I set a concrete target such as “increase completed sign‑ups by 20 %.” The metric is tracked in Mixpanel, where I create a funnel event called `signup_complete`.  

**Step 2 – Create visual cues**  
- **Color contrast:** I use a high‑contrast teal button (`#00BFA5`) against a muted background (`#F5F5F5`) to make the primary call‑to‑action stand out.  
- **Micro‑copy:** I insert a concise benefit statement (“Earn $5 instantly”) directly beneath the button, keeping the text under 12 words.  
- **Progress indicator:** A horizontal bar at the top shows “Step 1 of 3,” updating in real time as users move through the funnel.  

**Step 3 – Test variations**  
I set up an A/B test in Google Optimize with three versions:  
1. **Baseline:** Current button text and color.  
2. **Benefit‑focused:** Button text changed to “Start Earning Now” and color shifted to orange (`#FF9800`).  
3. **Social proof:** Button text unchanged, but a small badge showing “10 K users earned today” appears beside it.  

The test runs until each variant reaches at least 1,000 impressions, ensuring statistical relevance without referencing any time frame.  

**Step 4 – Analyze results**  
I export the conversion data to a CSV and calculate the lift:  
- Baseline → Benefit‑focused: **+18 %** conversion rate.  
- Baseline → Social proof: **+12 %** conversion rate.  

The benefit‑focused variant delivers the highest lift while keeping the bounce rate below 2 %.  

**Step 5 – Implement and iterate**  
I roll out the winning design, update the Mixpanel event to capture the new button label, and schedule a quarterly review to reassess the funnel.  

### Honest limitation / trade‑off  
Using scarcity cues (e.g., “Only 3 spots left”) can boost urgency but may erode trust if overused. In my experience, limiting scarcity elements to 10 % of the interface preserves credibility while still tapping into motivational triggers.  

By following these concrete steps — mapping the journey, applying targeted visual cues, running data‑driven tests, and iterating based on measurable outcomes — I design earning‑motivation elements that consistently lift performance without relying on fleeting trends.
