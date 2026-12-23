#pragma once

double goldstein(double eta, double tau, int n = 1000);

double analytical_concentration
(
    double x, double t, double C0,
    double u, double phi, double R,
    double k1, double k2
);