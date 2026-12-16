"""Helper functions for the penguin species project."""


def bill_ratio(bill_length_mm, bill_depth_mm):
    """Return bill length divided by bill depth.

    Works on single numbers or on whole pandas columns.
    A ratio of 2 means the bill is twice as long as it is deep.

    Parameters:
        bill_length_mm: bill length in millimetres (a number or a pandas column).
        bill_depth_mm: bill depth in millimetres (a number or a pandas column).

    Returns:
        The ratio, with no unit (mm divided by mm).
    """
    return bill_length_mm / bill_depth_mm


def classify_species(ratio, adelie_cut, gentoo_cut):
    """Guess a penguin's species from its bill ratio.

    ratio below adelie_cut              -> "Adelie"
    ratio from adelie_cut to gentoo_cut -> "Chinstrap"
    ratio of gentoo_cut or more         -> "Gentoo"
    A ratio exactly on a cut-off goes to the higher group.

    Parameters:
        ratio: one penguin's bill length divided by its bill depth.
        adelie_cut: the cut-off between Adelie and Chinstrap.
        gentoo_cut: the cut-off between Chinstrap and Gentoo.

    Returns:
        "Adelie", "Chinstrap" or "Gentoo".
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

    Parameters:
        predicted: list of guessed species.
        actual: list of real species, in the same order.

    Returns:
        A number from 0 to 100.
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
