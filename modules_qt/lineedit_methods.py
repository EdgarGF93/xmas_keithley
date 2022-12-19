




def text(lineedit):
    """
        Returns the string or float (if its possible) inside the lineedit_widget
    """
    try:
        return float(lineedit.text())
    except:
        return str(lineedit.text())