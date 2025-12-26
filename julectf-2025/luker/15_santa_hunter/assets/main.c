
undefined8 main(void)

{
  int iVar1;
  undefined8 uVar2;
  long in_FS_OFFSET;
  undefined4 local_bc;
  socklen_t local_b8;
  int local_b4;
  int local_b0;
  __pid_t local_ac;
  sockaddr local_a8;
  sockaddr local_98 [8];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_b4 = socket(2,1,6);
  memset(&local_a8,0,0x10);
  local_a8.sa_family = 2;
  local_a8.sa_data[2] = '\0';
  local_a8.sa_data[3] = '\0';
  local_a8.sa_data[4] = '\0';
  local_a8.sa_data[5] = '\0';
  local_a8.sa_data._0_2_ = htons(0x539);
  local_bc = 1;
  setsockopt(local_b4,1,2,&local_bc,4);
  iVar1 = bind(local_b4,&local_a8,0x10);
  if (iVar1 < 0) {
    puts("Unable to bind to socket");
    uVar2 = 2;
  }
  else {
    iVar1 = listen(local_b4,10);
    if (-1 < iVar1) {
      printf("Santa is listening on port %d...\n",0x539);
      while( true ) {
        while( true ) {
          do {
            local_b8 = 0x80;
            local_b0 = accept(local_b4,local_98,&local_b8);
          } while (local_b0 < 0);
          local_ac = fork();
          if (-1 < local_ac) break;
          perror("fork");
          close(local_b0);
        }
        if (local_ac == 0) break;
        close(local_b0);
      }
      close(local_b4);
      santa_finder(local_b0);
                    /* WARNING: Subroutine does not return */
      exit(0);
    }
    puts("Unable to listen on socket");
    uVar2 = 3;
  }
  if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
    return uVar2;
  }
                    /* WARNING: Subroutine does not return */
  __stack_chk_fail();
}

