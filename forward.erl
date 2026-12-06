-module(forward).
-export([main/0]).

dot(Row, V) -> lists:sum([A * B || {A, B} <- lists:zip(Row, V)]).

main() ->
    X = [1.0, 2.0],
    W1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]],
    W2 = [0.7, 0.8, 0.9],
    H = [max(0.0, dot(Row, X)) || Row <- W1],        % ReLU
    Z = dot(W2, H),
    io:format("~.4f~n", [1 / (1 + math:exp(-Z))]).
