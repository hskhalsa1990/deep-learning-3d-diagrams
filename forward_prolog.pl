% SWI-Prolog. Run: swipl -g main -t halt forward.pl
dot([], [], 0.0).
dot([A|As], [B|Bs], S) :- dot(As, Bs, S0), S is S0 + A * B.

relu(Z, H) :- H is max(0.0, Z).

main :-
    X  = [1.0, 2.0],
    W1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]],
    W2 = [0.7, 0.8, 0.9],
    findall(H, (member(Row, W1), dot(Row, X, Z), relu(Z, H)), Hs),
    dot(W2, Hs, Zout),
    Y is 1 / (1 + exp(-Zout)),
    format("~4f~n", [Y]).
