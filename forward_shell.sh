#!/bin/sh
# POSIX sh: arithmetic is delegated to awk, which is available on all Unix systems.
awk 'BEGIN {
  x[1]=1.0; x[2]=2.0
  W1[1,1]=0.1; W1[1,2]=0.2; W1[2,1]=0.3; W1[2,2]=0.4; W1[3,1]=0.5; W1[3,2]=0.6
  W2[1]=0.7; W2[2]=0.8; W2[3]=0.9
  out=0
  for (i=1;i<=3;i++) {
    z=W1[i,1]*x[1]+W1[i,2]*x[2]; h=(z>0)?z:0; out+=W2[i]*h
  }
  printf "%.4f\n", 1/(1+exp(-out))
}'
