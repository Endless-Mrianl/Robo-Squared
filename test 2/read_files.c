#include <stdio.h>

#define MAX_LENGTH 1000 // Maximum length of a line in the file

int main() {
    FILE *left_file, *right_file;
    char left_buffer[MAX_LENGTH], right_buffer[MAX_LENGTH];

    // Open left_wheel.txt in read mode
    left_file = fopen("left_wheel.txt", "r");
    if (left_file == NULL) {
        perror("Error opening left_wheel.txt");
        return 1;
    }

    // Read and print contents of left_wheel.txt
    printf("Contents of left_wheel.txt:\n");
    while (fgets(left_buffer, MAX_LENGTH, left_file) != NULL) {
        printf("%s", left_buffer);
    }
    fclose(left_file);

    // Open right_wheel.txt in read mode
    right_file = fopen("right_wheel.txt", "r");
    if (right_file == NULL) {
        perror("Error opening right_wheel.txt");
        return 1;
    }

    // Read and print contents of right_wheel.txt
    printf("\nContents of right_wheel.txt:\n");
    while (fgets(right_buffer, MAX_LENGTH, right_file) != NULL) {
        printf("%s", right_buffer);
    }
    fclose(right_file);

    return 0;
}
