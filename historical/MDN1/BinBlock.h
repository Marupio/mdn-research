/* BinBlock (Binary block)
   - Created 2005-01-25
   - An array of 8 BinRows
*/

#include "BinRow.h"
#include <stdio.h>

class BinBlock
{
public:
	int getcell(int x, int y);
	void putcell(int x, int y, int newval);

private:
	BinRow brRows[8];
};