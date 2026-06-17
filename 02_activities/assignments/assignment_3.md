# Data Visualization

## Assignment 3: Final Project

### Requirements:
- We will finish this class by giving you the chance to use what you have learned in a practical context, by creating data visualizations from raw data. 
- Choose a dataset of interest from the [City of Toronto’s Open Data Portal](https://www.toronto.ca/city-government/data-research-maps/open-data/) or [Ontario’s Open Data Catalogue](https://data.ontario.ca/). 
- Using Python and one other data visualization software (Excel or free alternative, Tableau Public, any other tool you prefer), create two distinct visualizations from your dataset of choice.  

Used: daily-shelter-overnight-service-occupancy-capacity-2025.csv
Source: https://open.toronto.ca/dataset/daily-shelter-overnight-service-occupancy-capacity/


Figure 1: 

- For each visualization, describe and justify: 
    > What software did you use to create your data visualization?

I use python pandas and matplotlibs 

    > Who is your intended audience? 

My intended audience are policymakers to help them understand if the city's homeless beds are utilized and at what capacity. 
    
    > What information or message are you trying to convey with your visualization? 

I try to convey that the beds are at max capacity and the capacity flucuates over time. This is in hopes that such information would be usefull for policy planning. 
    
    > What aspects of design did you consider when making your visualization? How did you apply them? With what elements of your plots? 

I wanted to do a line graph and generate a simplicist graph for increased clairty such that one can easily understand how much beds are available each month and how much is being used each month. 
    
    > How did you ensure that your data visualizations are reproducible? If the tool you used to make your data visualization is not reproducible, how will this impact your data visualization? 

This is a simple gragh. The dataset is clearly linked and accessible from city of Toronto. I used a python script, as such, the graph should be reproducible everytime. 
    
    > How did you ensure that your data visualization is accessible?  

Blue and orange are very contrasty colors that should be visualized by colorblind people. 
    
    > Who are the individuals and communities who might be impacted by your visualization?  

I believe front line staff and people interested in the housing/homeless crises would be most appreicative of the graph as it clearly indicates that the system is full for bed based shelters in Toronto. 
    
    > How did you choose which features of your chosen dataset to include or exclude from your visualization? 

I included exclusively bed based shelter, as this was simple metric for gauging shelter needs. I could have included room based shelter, but multiple people could be in a room, so I chose to focus on beds to make the data visalization cleaner. I exlucded the organization and location to help with the graph message, however, future graphs could indidate geography as that is equally important for providing housing access. 
    
    > What ‘underwater labour’ contributed to your final data visualization product?

The data is obviously collected via the many organizations that help with housing/shelter in Toronto, many of them are volunteer based. 

Figure 2: 

- For each visualization, describe and justify: 
    > What software did you use to create your data visualization?

I used excel using the same data source as Figure1. 

    > Who is your intended audience? 
The intended audience is early system stateholder meetings to estimate rough capacity and state of the shelter capacity in Toronto in 2025.    

    > What information or message are you trying to convey with your visualization? 

The information conveys all entries recorded for occupied beds (blue) and unoccopied beds(organge). The chart shows the amount of low capacity the system has. 
    
    > What aspects of design did you consider when making your visualization? How did you apply them? With what elements of your plots? 

I used blue and orange colors which is an element good to for color blind distinguishable. I wanted to be fully transparant, as such, all entries are graphed rather than summarized entries. As such, the graph is able to convey a scale for the size of the data enteries recorded that Figure 1 could not, as well as convey that the maximum number of shelter beds per entry are roughly (ie, ~250 beds is a highest a single organization/entry). 
    
    > How did you ensure that your data visualizations are reproducible? If the tool you used to make your data visualization is not reproducible, how will this impact your data visualization? 

Excel is weakly to not being reproducible. Using excel decreases the transparancy of the visualization, and without extensive documentation, re-tracing how the visualization was done would be harder. At the same time, the source for the dataset is clearly stated in this assignment document. 
    
    > How did you ensure that your data visualization is accessible? 

I used blue and orange colors which is an element good to for color blind distinguishable. There is both a legend, as well as titles, including for x and y-axis. 
    
    > Who are the individuals and communities who might be impacted by your visualization?  

Similar to Figure 1, I believe front line staff and people interested in the housing/homeless crises would be most appreicative of the graph as it clearly indicates that the system is full for bed based shelters in Toronto. 

    
    > How did you choose which features of your chosen dataset to include or exclude from your visualization? 

I included occupied and unoccupied beds, but not rooms, as I believe beds represent the majority of the housing data, and is a good presentative guage for shelter needs. I did not include time in the x-axis, just number of entries recorded (a kind of pseudotime), for both graphing simplicity and to highlight the amount of entries available. Future graph could group by month or time like Figure 1. 

    
    > What ‘underwater labour’ contributed to your final data visualization product?

Once again, similar to Figure 1, the data is obviously collected via the many organizations that help with housing/shelter in Toronto, many of them are volunteer based. The sheer amount of data points in this figure highlights the amount of work is done to source the data. 

- This assignment is intentionally open-ended - you are free to create static or dynamic data visualizations, maps, or whatever form of data visualization you think best communicates your information to your audience of choice! 
- Total word count should not exceed **(as a maximum) 1000 words** 
 
### Why am I doing this assignment?:  
- This ongoing assignment ensures active participation in the course, and assesses the learning outcomes: 
* Create and customize data visualizations from start to finish in Python
* Apply general design principles to create accessible and equitable data visualizations
* Use data visualization to tell a story  
- This would be a great project to include in your GitHub Portfolio – put in the effort to make it something worthy of showing prospective employers!

### Rubric:

| Component         | Scoring  | Requirement                                                                 |
|-------------------|----------|-----------------------------------------------------------------------------|
| Data Visualizations | Complete/Incomplete | - Data visualizations are distinct from each other<br>- Data visualizations are clearly identified<br>- Different sources/rationales (text with two images of data, if visualizations are labeled)<br>- High-quality visuals (high resolution and clear data)<br>- Data visualizations follow best practices of accessibility |
| Written Explanations | Complete/Incomplete | - All questions from assignment description are answered for each visualization<br>- Explanations are supported by course content or scholarly sources, where needed |
| Code              | Complete/Incomplete | - All code is included as an appendix with your final submissions<br>- Code is clearly commented and reproducible |

## Submission Information

🚨 **Please review our [Assignment Submission Guide](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md)** 🚨 for detailed instructions on how to format, branch, and submit your work. Following these guidelines is crucial for your submissions to be evaluated correctly.

### Submission Parameters:
* Submission Due Date: `23:59 -  2026-06-16`
* The branch name for your repo should be: `assignment-3`
* What to submit for this assignment:
    * A folder/directory containing:
        * Two distinct data visualizations (for example, PNGs, PDFs, or screenshots)
        * Two Markdown files answering all questions for each visualization (including a link to your dataset in both files)
        * One Python file contains the complete code and visualization, and another file (with or without code) contains the visualization.
* What the pull request link should look like for this assignment: `https://github.com/<your_github_username>/visualization/pull/<pr_id>`
    * Open a private window in your browser. Copy and paste the link to your pull request into the address bar. Make sure you can see your pull request properly. This helps the technical facilitator and learning support staff review your submission easily.

Checklist:
- [ ] Create a branch called `assignment-3`.
- [ ] Ensure that the repository is public.
- [ ] Review [the PR description guidelines](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md#guidelines-for-pull-request-descriptions) and adhere to them.
- [ ] Verify that the link is accessible in a private browser window.

If you encounter any difficulties or have questions, please don't hesitate to reach out to our team via our Slack. Our Technical Facilitators and Learning Support staff are here to help you navigate any challenges.
