/*
This program is a prototype for the hardware portion of the Radial Scanner project

The program can handle four types of commands
- change the z and theta resolutions (just tell the subsequent motors how much they need to move each time)
- move the z motor to the next step
- move the theta motor
- take a distance reading and return the value back to the serial monitor

*/


#define THETA_MODE 1
#define Z_MODE 2

#include "Adafruit_VL53L0X.h"
int current_mode = 0;
#define BUFFER_SIZE 8
char UART_input_buffer[BUFFER_SIZE];
Adafruit_VL53L0X tof = Adafruit_VL53L0X();
VL53L0X_RangingMeasurementData_t distance;

int message_char_index = 0;
bool message_complete = false;

void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);
  

}

void loop() {
  // read a string input from the serial monitor
  request_UART_message(false);
  //Serial.println(custom_strcmp(UART_input_buffer, "cum\n"));
  if(message_complete)
  {
    if(custom_strcmp(UART_input_buffer, "theta\n"))
    {
      Serial.println("Requested theta control");
      current_mode = THETA_MODE;

      //Serial.println(UART_input_buffer);
    } else if (custom_strcmp(UART_input_buffer, "z\n")) {
      Serial.println("Requested z control");
      current_mode = Z_MODE;
    } else { //handles numerical values to 
      switch (current_mode)
      {
        case THETA_MODE:
          Serial.print("set theta to ");
          Serial.println(UART_input_buffer);
          break;
        case Z_MODE:
          Serial.print("set z to ");
          Serial.println(UART_input_buffer);
          break;
      }
    }
    // Serial.println(UART_input_buffer);
    clear_buffer(UART_input_buffer, BUFFER_SIZE);
    message_complete = false;
  }

  // now that any serial input is read, we need to determine what to do


  
}

int custom_strcmp(char* string_one, char* string_two)
{
  while(*string_one && (*string_one == *string_two))
  {
    string_one++;
    string_two++;
  }
  return (*string_one == *string_two);
}

void clear_buffer(char* buffer, int size)
{
  for (int i = 0; i < size; i++)
  {
    buffer[i] = "";
  }
}

void request_UART_message(bool value)
{
  if(value && !message_complete)
  {
    while(Serial.available() == 0);
  }
  while (Serial.available() > 0)
  {
    char incoming_byte = Serial.read();
    UART_input_buffer[message_char_index] = incoming_byte;
    message_char_index += 1;
    if (incoming_byte == '\n' || message_char_index == BUFFER_SIZE - 2) // either the command ended early or we are at the end of allowed space
    {
      UART_input_buffer[message_char_index] = '\0';
      message_char_index = 0;
      message_complete = true;
      break;
    }
  }
}