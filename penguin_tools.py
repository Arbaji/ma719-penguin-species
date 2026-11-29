"""Helper functions for the penguin species project."""


def bill_ratio(bill_length_mm, bill_depth_mm):
    """Return bill length divided by bill depth.

    Works on single numbers or on whole pandas columns.
    A ratio of 2 means the bill is twice as long as it is deep.
    """
    return bill_length_mm / bill_depth_mm


def classify_species(ratio, adelie_cut, gentoo_cut):
    """Guess a penguin's species from its bill ratio.

    ratio below adelie_cut              -> "Adelie"
    ratio from adelie_cut to gentoo_cut -> "Chinstrap"
    ratio of gentoo_cut or more         -> "Gentoo"
    A ratio exactly on a cut-off goes to the higher group.
    """
    if ratio < adelie_cut:
        return "Adelie"
    if ratio < gentoo_cut:
        return "Chinstrap"
    return "Gentoo"


def accuracy_percent(predicted, actual):
    """Return the percentage of predictions that match the true labels.

    predicted and actual are lists of the same length.
    Raises ValueError if the lists are empty or have different lengths,
    because a percentage of nothing has no meaning.
    """
    if len(predicted) == 0:
        raise ValueError("there are no predictions to score")
    if len(predicted) != len(actual):
        raise ValueError("predicted and actual must be the same length")

    correct = 0
    for guess, truth in zip(predicted, actual):
        if guess == truth:
            correct = correct + 1
    return 100 * correct / len(predicted)
