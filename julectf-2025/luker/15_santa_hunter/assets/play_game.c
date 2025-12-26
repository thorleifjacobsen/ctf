
undefined8 play_game(undefined4 param_1)

{
  bool bVar1;
  int iVar2;
  undefined4 local_14;
  
  local_14 = 0;
  bVar1 = true;
  while (bVar1) {
    print_options(param_1,local_14);
    iVar2 = read_choice(param_1);
    if (iVar2 == -1) {
      sendln(param_1,"\nI didn\'t understand that.\n");
    }
    else {
      switch(local_14) {
      case 0:
        if (iVar2 == 1) {
          local_14 = 1;
        }
        else if (iVar2 == 2) {
          local_14 = 2;
        }
        else if (iVar2 == 3) {
          local_14 = 3;
        }
        else if (iVar2 == 4) {
          local_14 = 4;
        }
        else if (iVar2 == 5) {
          bVar1 = false;
        }
        else {
          sendln(param_1,"Choose a valid number.\n");
        }
        break;
      case 1:
        if (iVar2 == 1) {
          local_14 = 3;
        }
        else if (iVar2 == 2) {
          sendln(param_1,s_A_broken_wind-up_Santa_sputters:_004024a0);
        }
        else {
          local_14 = 0;
        }
        break;
      case 2:
        if (iVar2 == 1) {
          local_14 = 3;
        }
        else {
          local_14 = 0;
        }
        break;
      case 3:
        if (iVar2 == 1) {
          local_14 = 5;
        }
        else if (iVar2 == 2) {
          sendln(param_1,"\nYou peek behind a gingerbread house.\n");
        }
        else {
          local_14 = 0;
        }
        break;
      case 4:
        if (iVar2 == 1) {
          local_14 = 5;
        }
        else {
          local_14 = 0;
        }
        break;
      case 5:
        bVar1 = false;
        break;
      default:
        bVar1 = false;
      }
    }
  }
  sendln(param_1,"Thanks for playing!\n");
  return 0;
}

