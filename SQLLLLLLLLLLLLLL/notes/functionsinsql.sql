select char_length("hello there") as charcterlength;
-- note : space is also consider as a one character

select character_length("hello there") as charcterlength;

select concat("hello ", "there") as concatenatedtext;

select find_in_set("e","h,e,l,l,o") as finding;

select lcase("HELLO THERE");

select ucase("hello there");

select left("VIRATKOHLI",6);

select right("VIRATKOHLI",6);

select length("VIRAT KOHLI");

select ltrim("       virat kohli");

select mid("sir vivan richards",5,5);

select repeat("virat kohli",3);

select replace("virat kohli","virat","king");

select reverse("virat kohli");