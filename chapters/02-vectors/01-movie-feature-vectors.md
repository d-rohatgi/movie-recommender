# Lesson 2.1 — Reading a movie-feature vector

A feature is a measured or assigned attribute. In this synthetic catalog, describe each movie using two features in the order (action, comedy). Each uses the same scale from 0 (none) to 5 (high).

A feature vector stores these numbers in order. A movie with action 4 and comedy 1 has vector (4, 1). It has dimension 2 because it has two coordinates. In Python, if movie = (4, 1), then movie[0] reads action and movie[1] reads comedy.

The coordinates describe the film itself. A viewer’s rating is a separate observation. The fixed feature order lets a later similarity calculation compare action with action and comedy with comedy across movies.
