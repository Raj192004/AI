% Facts:
in_room(bananas).
in_room(chair).
in_room(monkey).
clever(monkey).
can_climb(monkey, chair).
tall(chair).
% Rules:
can_reach(X, Y) :- clever(X), is_close(X, Y).
get_on(X, Y) :- can_climb(X, Y).
under(X, Y) :- in_room(X), in_room(Y), is_close(X, Y).
is_close(X, Y) :- in_room(Y), can_climb(X, Y).
% Query:
% get_on(X,Y), under(Y,Z).