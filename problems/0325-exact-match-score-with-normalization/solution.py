# Cell 1
import string

def exact_match_score(predictions: list[str], references: list[str]) -> float:
    """
    Calculate the exact match score between predictions and references.
    
    Args:
        predictions: List of predicted strings
        references: List of reference (ground truth) strings
    
    Returns:
        Exact match score as a float between 0 and 1
    """
    # Your code here
    def normfunc(x):
        x1 = " ".join(x.split())
        return ''.join(a.lower() for a in x1 if a not in string.punctuation)
    
    if (len(predictions) == 0) or (len(references) == 0):
        return 0
    else:
        exact_sims = 0
        denom = 0
        for i in range(len(predictions)):
            if i <= len(references):
                
                 if normfunc(predictions[i]).strip() == normfunc(references[i]).strip():
                     
                     exact_sims+=1
            else:
                denom+=1
            
        exact_match_score = exact_sims/(denom + len(references))
                
    return exact_match_score