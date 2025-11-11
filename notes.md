## Design
1. Come up with input, output files for testing. 
2. Come up with some user requests (including the example_request)
I thought of 5 categories that children would probably like as examples. 
Currently the categories are not accurate.
3. Although Chain of THought might be needed somewhere, but the reasoning here is not that much and we need creativity
4. Usually some of the prompt should be in the system part, but currently we only acess the user part


## Conclusions
5. After getting the results, the baseline is actually similar to that of the detailed prompt. (The files in old were generated incorrectely, the token and temp weren't changed)
So having a judge doesn't actually make a big difference, but the user interaction might be a useful function.

6. After testing different prompts. 
Without giving clear intstructions, the gpt will typically generate the same response. Even if you give an arc that is (rise, fall), gpt wouldn't generate a bad ending. 
Basically, the request is larger than the arc, but if tell it to follow an arc that makes sense, it will do so (rise, fall, rise). 
However, little chain of thought is needed here, or the gpt will not format it as a story, but include his processing thought.

7. The category currently is pretty trivial, I guess we need story experts or think more about what kind of story we want and give me precise instructions. On top of that we should give an arc input. The judge should judge if the arc is consistent with the story.