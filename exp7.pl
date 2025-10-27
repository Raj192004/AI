% Checking Even and Odd
even(0).
even(N) :- N > 0, N1 is N-2, even(N1).
odd(1).
odd(N) :- N > 1, N1 is N-2, odd(N1).
% Maximum of two numbers
max(X, Y, X) :- X >= Y.
max(X, Y, Y) :- Y > X.
% Simple Arithmetic Calculator
add(X, Y, R) :- R is X + Y.
sub(X, Y, R) :- R is X - Y.
mul(X, Y, R) :- R is X * Y.
div(X, Y, R) :- Y =\= 0, R is X / Y.
QUERIES:
| ?- even(4).
yes
| ?- odd(7).
yes
| ?- max(10, 25, M).
M = 25 ? ;
no
| ?- add(5, 7, R).
R = 12 ? ;
no