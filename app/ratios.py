def ajouter_ratios(X):
    X = X.copy()
    X['pieces_par_foyer'] = X['total_rooms'] / X['households']
    X['chambres_par_piece'] = X['total_bedrooms'] / X['total_rooms']
    X['personnes_par_foyer'] = X['population'] / X['households']
    return X