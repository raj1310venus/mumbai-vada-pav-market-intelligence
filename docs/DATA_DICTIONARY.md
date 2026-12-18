# Data dictionary

## vendors.csv (one row per outlet record)

| Column | Meaning |
|---|---|
| `Vendor_ID` | Unique ID (MVP-0001 format) |
| `Business_Name` | Name as listed |
| `Locality` | Locality label (not standardised across sources) |
| `Jurisdiction` | Greater Mumbai or other |
| `Type_Group` | Stall/counter or shop/restaurant/other |
| `Corridor` | Western, Central, Harbour or interchange |
| `Verification` | Verification level of the record |
| `Confidence` | Author confidence in the record |
| `Source_Count` | Independent sources beyond the first |
| `Status_Flag` | Closure or demolition note |
| `Address_Master` | Address in the first workbook |
| `Address_Check` | Confirmed, Refined, Conflict or Not re-checked |
| `Address_Best` | Best address after verification |
| `Address_Alternative` | Conflicting address from another source |
| `PIN_Best` | Postal code where stated |
| `Lat` | Latitude, only if a listing states it |
| `Lon` | Longitude, only if a listing states it |
| `Coord_Quality` | Whether the coordinate is confirmed or approximate |
| `Master_Rating` | Rating from the master listing |
| `Master_Rating_Count` | Reviews behind the master rating |
| `Master_Rating_Platform` | Platform of that rating |
| `Hours` | Opening hours text as listed |
| `Max_Review_Count` | Highest review count seen across platforms |
| `Price_A` | Classic price, grade A (platform menu) |
| `Price_B` | Classic price, grade B |
| `Price_C` | Classic price, grade C |
| `Price_D` | Classic price, grade D |
| `Best_Price` | Price of the highest available grade |
| `Best_Price_Grade` | Grade of Best_Price |
| `F_Address` | 1 if address confirmed or refined |
| `F_Rating_Count` | 1 if a rating with a count exists |
| `F_Named_Rating` | 1 if the rating platform is named |
| `F_Price_Recent` | 1 if a recent classic price (A–C) exists |
| `F_Price_Current` | 1 if a current platform price (A) exists |
| `F_Coords` | 1 if valid coordinates exist |
| `F_Multi_Source` | 1 if two or more sources |
| `Evidence_Points` | Sum of the seven F_ flags (0–7) |
| `Evidence_Tier` | Strong 5–7, Moderate 3–4, Thin 0–2 |
| `Queue_Score` | Research queue priority score |
| `Queue_Rank` | Rank by queue score |
| `Next_Action` | What to verify next |
| `Evidence_Rank` | Rank by evidence points |
| `Phone_Listed` | 1 if a public business phone exists (number not published) |

## ratings.csv

One row per platform rating: Vendor_ID, Platform, Rating, Review_Count, Observed, Source_URL, Origin.

## price_observations.csv

One row per menu or price observation: Item, Item_Group, Is_Classic, Price_INR, Grade (A–D), Context, Observed, Source_URL, Origin.

## coordinates.csv

Sourced coordinates: Latitude, Longitude, Role (used or not used), Source_note, Source_URL.

## change_log.csv

Every value changed in the verification pass: old value, new value, source URL, date.

## vendor_hours.csv / .json

Parsed opening and closing time in minutes since midnight (1440+ means after midnight).

## baseline_counts.json

Counts of the first workbook before verification, used for before and after comparison.
