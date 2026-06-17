# Data Visualization

## Assignment 2: Good and Bad Data Visualization

### Requirements:

- Data visualizations are important tools for communication and convincing; we need to be able to evaluate the ways that data are presented in visual form to be critical consumers of information 
- To test your evaluation skills, locate two public data visualizations online, one good and one bad  
    - You can find data visualizations at https://public.tableau.com/app/discover or https://datavizproject.com/, or anywhere else you like! 
- For each visualization (good and bad):  
    - Explain (with reference to material covered up to date, along with readings and other scholarly sources, as needed) why you classified that visualization the way you did.
      ```
      Good: https://public.tableau.com/app/profile/tedy.iskandar/viz/FishingSpotinIndonesia/Dashboard
      Bad: Focusing on first noodle bowl graph only: https://public.tableau.com/app/profile/aakarsh/viz/BeyondtheBowlIronViz2026/Noodles_History
      Sources: Class course contents.  

      For the good visualization. 1st: The central point is readily apparent from both the title and the map showing where the most concentrated fishing activity is in Indonesia. 2nd: The choice of using a geographic map suits the topic because the topic is inherently spatial. The map quickly orients the reader to the correct location and highlights where activity concentrates, providing far more geographic information than a bar chart could. This matches the Financial Times Visual Vocabulary, which reserves spatial maps for cases where geographic location matters most. rd: The design uses several Gestalt principles such as proximity and similarity make the dense teal cluster around Papua read instantly as one "hot zone," and enclosure (the dashed circles) ties regions to their annotations — which lowers my extraneous cognitive load in understanding the map.As well, because bubble size encodes fishing hours, this layers a second variable onto the map without crowding it.

      The bad one is about noodle consumption. 1st: The choice of irregular polygon shapes is an inaccurate way to encode the data because the area is an approximate encoding, and irregular shapes make estimating relative size even harder. 2nd: This hampers my ability to gauge differences between countries without reading the text labels, so the chart struggles to convey magnitude. 3rd: The photographic noodle background adds unwanted visual elements; despite conveying only a limited set of information, the chart feels cluttered and adds extra unncessary cognitiv. Additionally, the tiny text and flags worsen legibility, and unlabelled flags leave readers guessing which country is which. Additionally,lumping remaining countries into Rest of the World with no stated reason for cutoff weakens data transparancy. I do believe other types of graph choices would avoid such a problem. Lastly, it makes no sense that the numbers are in billions, but when you hover on them, it reads the number as millions. It also not clear where the data came from, thus overall poor provenance rhetoric. 

      ```
    - How could this data visualization have been improved?  
      ```
     For the good visualization. 1st: The bubble colors need more contrast. While color encodes vessel origin (Indonesian versus other flags), the choice of muted yellow-green, if replaced with more flashy color such as red, would enhance visual distinction, thus a stronger contrast would let readers separate the categories more easily at a glance. 2nd: Since bubble size encodes fishing hours, a size-to-hours legend (showing a 100-hour versus 1,000-hour circle) would let readers estimate magnitude more accturally and recover any lost precision with the visualiations. 3rd:  Overlapping circles hide individual values, one could reduce bubble opacity or add border lines(especially in the dense Papua cluster) to help preserve the number of bubbles that are recorded. 

      For the bad visualization. 1st: I would replace the chart entirely with a bar chart (or a part-to-whole bar chart grouped by region) so people can visually rank each country's noodle consumption using length along a common axis, to more accurately form of encoding the data per FT Visual Vocabulary, unlike this new invented layout. 2nd-5th adjustment: Barring that, I would remove the noodle background (or replace it with a simpler illustration) to reduce background distractions. To further reduce cognitive load, I would enlarge the numbers and flags, and add country names beside each flag since many readers may not recognize them. I would additionally, and color-code each region so it is clearer which country belongs where, thus contributing to a cleaner layout convention. Lastly, more stylistically, I would swap the background for an illustration of each region's most-consumed noodle type, and thus being able to add further layer of information, and giving a purpose to the background illustration. 

      
      ```
- Word count should not exceed (as a maximum) 500 words for each visualization (i.e. 
300 words for your good example and 500 for your bad example)

### Why am I doing this assignment?:

- This assignment ensures active participation in the course, and assesses the learning outcomes
* Apply general design principles to create accessible and equitable data visualizations
* Use data visualization to tell a story

### Rubric:

| Component               | Scoring   | Requirement                                                 |
|-------------------------|-----------|-------------------------------------------------------------|
| Data viz classification and justification | Complete/Incomplete | - Data viz are clearly classified as good or bad<br />- At least three reasons for each classification are provided<br />- Reasoning is supported by course content or scholarly sources |
| Suggested improvements  | Complete/Incomplete | - At least two suggestions for improvement<br />- Suggestions are supported by course content or scholarly sources |

## Submission Information

🚨 **Please review our [Assignment Submission Guide](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md)** 🚨 for detailed instructions on how to format, branch, and submit your work. Following these guidelines is crucial for your submissions to be evaluated correctly.

### Submission Parameters:
* Submission Due Date: `23:59 -  2026-06-09`
* The branch name for your repo should be: `assignment-2`
* What to submit for this assignment:
    * This markdown file (assignment_2.md) should be populated and should be the only change in your pull request.
* What the pull request link should look like for this assignment: `https://github.com/<your_github_username>/visualization/pull/<pr_id>`
    * Open a private window in your browser. Copy and paste the link to your pull request into the address bar. Make sure you can see your pull request properly. This helps the technical facilitator and learning support staff review your submission easily.

Checklist:
- [ ] Create a branch called `assignment-2`.
- [ ] Ensure that the repository is public.
- [ ] Review [the PR description guidelines](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md#guidelines-for-pull-request-descriptions) and adhere to them.
- [ ] Verify that the link is accessible in a private browser window.

If you encounter any difficulties or have questions, please don't hesitate to reach out to our team via our Slack. Our Technical Facilitators and Learning Support staff are here to help you navigate any challenges.
