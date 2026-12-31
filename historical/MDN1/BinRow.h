/* BinRow (Binary row)
 - Created 2005-01-20, daveapproved 2005-01-25
 - Assumes 16 bit integers
 - Treats a 16 bit integer as an array of eight 2 bit groups
 - First bit is sign, second bit is value.
 - Follows this format:
  [----CellBit-----]
  [0123456789ABCDEF]
  [+0+1+2+3+4+5+6+7]
*/
# include <stdio.h>
#include "OverRow.h"

class BinRow
{
public:
	BinRow();
	BinRow(int cell[8]);
	BinRow(int in0, int in1, int in2, int in3, int in4, int in5,
			int in6, int in7);
	void putcell(int cell[8]);
	void putcell(int x, int newval);
	void putcell(int in0, int in1, int in2, int in3, int in4, int in5,
			int in6, int in7);
	int getcell(int x);
	void getcell(int cell[8]);
	//void getcell(OverRow &orOut); //get rid of this one, add to OverRow
	void addcell(int x, int value, int &carryright,	OverRow &orCarryOverTop);
	void addrow(int x, OverRow &orAddRow, int &carryright,
		OverRow &orCarryOverTop);
	// When adding a number at 4th pos, we know no CO will occur earlier
	// so int x parameter is to clip this.
	void zero();
	void display(int start, int end, int cursorx, int linex, char linetype);
	// start and end handles displays that may run past end of screen
	// linex is to allow seperators in display, but must have linetype
	// no seperator, set linetype to zero
	// recommend 179:| (minor) and 186:|| (major)
//	void write( FILE * out);
//	int read(FILE * in);
//	int operator== (CellRow &crIn);
//	int operator!= (CellRow &crIn);

private:
	unsigned short int CellBit;
};
