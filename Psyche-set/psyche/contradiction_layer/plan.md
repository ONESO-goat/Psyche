# Plan md

## short brief

We want the software to get the theory, then determine whether it has flaws. 



## Straight-forward Structure 

1. Takes in theory

General: "Apples are very good for the human body" - draft 1

``` py
def contradiction_layer(general_theory: Sequence[str]): # Sequence means "only read the data; Don't change anything"
    pass
```


2. look into available data 

Contradiction_layer: Get me data that makes this direct claim incorrect.

Achieved data: Apples can actually be harmful due to cyanide in chewed seeds, digestive distress from excess fiber or fructose, pesticide residues, mold toxins, and drug interactions.


3. sends over data that

Contradiction_layer: Check this out *sends Achieved data*

General: Got it. Ill do some revisions


4. The general revises

General: "Apples have positive effects for the human body; however, a danger to keep an eye for are apple seeds, as they consist of cyanide. Another danger to keep eye for is excess fiber or fructose, pesticide residues, mold toxins, and drug interactions." - draft 2

General: This info may be useful for general cyanide, let me send this data back to rosa for further notice.



