"""Solutions: Control Flow - Challenging (Q9-Q11)"""

# Q9. Prime numbers between 1 and 50
primes = []
for n in range(2, 51):
    is_prime = True
    for divisor in range(2, int(n ** 0.5) + 1):   # only need to check up to √n
        if n % divisor == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(n)
print("Primes:", primes)

# Q10. Pyramid
rows = 4
for row in range(1, rows + 1):
    spaces = " " * (rows - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)

# Q11. Early stopping simulator
val_losses = [0.9, 0.7, 0.6, 0.62, 0.64, 0.65, 0.5]
patience = 3
best_loss = float("inf")      # start with "infinitely bad"
best_epoch = 0
epochs_without_improvement = 0

for epoch, loss in enumerate(val_losses, start=1):
    print(f"Epoch {epoch}: val_loss = {loss}")
    if loss < best_loss:
        best_loss = loss
        best_epoch = epoch
        epochs_without_improvement = 0
    else:
        epochs_without_improvement += 1
        if epochs_without_improvement >= patience:
            print("No improvement for 3 epochs -> stopping early.")
            break

print(f"Best epoch: {best_epoch}, best loss: {best_loss}")
