/* CellRow
 - Created 2004-05-20
 - Tested 2004-06-13 - dave approved
 - An array of 3 ushorts (16 bit) that behaves as
   an array of 8 shorts (6 bits)
 - Follows this format:
  [---CellBit[0]---][---CellBit[1]---][---CellBit[2]---]
  [0123456789ABCDEF][0123456789ABCDEF][0123456789ABCDEF]
  [+00000+11111+222  22+33333+44444+5  5555+66666+77777]
 - Do not attempt values greater than |31| in putcell or
   constructors
*/
# include <stdio.h>
#include "OverRow.h"

class CellRow
{
public:
	CellRow();
	CellRow(int cell[8]);
	CellRow(int in0, int in1, int in2, int in3, int in4, int in5,
			int in6, int in7);
	void putcell(int cell[8]);
	void putcell(int x, int newval);
	void putcell(int in0, int in1, int in2, int in3, int in4, int in5,
			int in6, int in7);
	int getcell(int x);
	void getcell(int cell[8]);
	//void getcell(OverRow &orOut); //get rid of this one, add to OverRow
	void addcell(int x, int value, int base, int &carryright,
		OverRow &orCarryOverTop);
	void addrow(int x, OverRow &orAddRow, int base, int &carryright,
		OverRow &orCarryOverTop);
	// When adding a number at 4th pos, we know no CO will occur earlier
	// so int x parameter is to clip this.
	void zero();
	void display(int cursorx);
	void write( FILE * out);
	int read(FILE * in);
	int operator== (CellRow &crIn);
	int operator!= (CellRow &crIn);

private:
	unsigned short int CellBit[3];
};
