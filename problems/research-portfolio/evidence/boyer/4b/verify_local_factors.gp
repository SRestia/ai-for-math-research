\\ Fixed local arithmetic for the two 3-isogenous curves. Run with gp -q -f.
verify_boyer_factors() = {
my(n = 195531948127362286622);
my(A = ellinit([0, 0, 0, 0, 16*n^2]));
my(E = ellinit([0, 0, 0, 0, -432*n^2]));
my(bad_primes = [2,3,7,13,37,59,73,103,12589]);
my(at_a = vector(#bad_primes,i,elllocalred(A,bad_primes[i])[4]));
my(at_e = vector(#bad_primes,i,elllocalred(E,bad_primes[i])[4]));
my(change_a,change_e);
if (at_a != [3,2,3,3,3,3,3,3,3], error("local factors on A"));
if (at_e != [1,2,3,3,3,1,3,3,3], error("local factors on E"));
if (ellglobalred(A)[3] != 13122 || ellglobalred(E)[3] != 1458, error("Tamagawa products"));
ellminimalmodel(A,&change_a);
ellminimalmodel(E,&change_e);
if (abs(change_a[1]) != 2 || abs(change_e[1]) != 2, error("minimal differential scaling"));
print("Tamagawa products 13122 and 1458; common minimal change of scale 2.");
};
iferr(verify_boyer_factors(),err,print(err); quit(1));
quit(0);
