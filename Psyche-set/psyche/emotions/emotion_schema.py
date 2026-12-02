from enum import Enum
from pydantic import ConfigDict
import numpy as np 

def grid_template() -> np.ndarray:
    return np.zeros(5,5)

class EMOTIONS(Enum):
    model_config = ConfigDict(frozen=True) # makes it final. No changes can be done during the program.

    NEUTRAL = "gray"       
    JOY = "yellow"         
    ANGER = "red"
    DISGUST = "dark_green"
    SURPRISE = "light_orange"
    SADNESS = "medium_blue"
    FEAR = "purple"
    TRUST = "teal"
    ENVY = "green"
    GUILT = "brown"
    PRIDE = "gold" 
    CONFUSION = "silver"   
    OVERWHELM = "slate"  
"""
    Emotions? Emotions are a unique trait in LINX's. When forming a memory, an emotion is taken 
    out of the event depending the the 5x5 grid, rather than an AI choosing an emotion.
    example;
    [ 0.3  0.5  0.4  0.9  0.5] # joy - Joy is dominate
    [ 0.0  0.0  0.0  0.2  0.0] # anger - Mini anger
    [ 0.0  0.0  0.4  0.3  0.2] # sadness - Everyone feels slight sadness am I right?
    [ 0.0  0.0  0.0  0.0  0.0] # disgust - Disgust is non-existent
    [ 0.2  0.2  0.2  0.2  0.2] # fear - fear is staying consistent 

    final output: Joy, leading to anxiety 

    NOTE: Explain this better later
    
""" 