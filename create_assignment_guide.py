from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

doc = Document()

# Title
title = doc.add_heading('CSC1107 - Advanced Machine Learning', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_heading('Assignment Guide: Reinforcement Learning and Decision Modelling', level=1)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Introduction
doc.add_heading('Introduction', level=1)
doc.add_paragraph(
    'This guide provides a comprehensive approach to completing the Reinforcement Learning assignment. '
    'The assignment focuses on implementing multi-armed bandit algorithms, conducting experiments, '
    'and analysing decision-making behaviour. The emphasis is on experimental reasoning and interpretation.'
)

# Part 1
doc.add_heading('Part 1: Multi-Armed Bandit Environment (20 marks)', level=1)

doc.add_heading('Overview', level=2)
doc.add_paragraph(
    'You need to implement a k-armed bandit environment with k=5 arms. Each arm produces stochastic rewards '
    'following a defined distribution.'
)

doc.add_heading('Implementation Approach', level=2)
doc.add_paragraph('Recommended structure for the bandit environment:')

code1 = doc.add_paragraph()
code1.add_run('''
import numpy as np

class MultiArmedBandit:
    def __init__(self, k=5, reward_type='gaussian'):
        """
        Initialize k-armed bandit environment.

        Args:
            k: Number of arms (default 5)
            reward_type: 'gaussian' or 'bernoulli'
        """
        self.k = k
        self.reward_type = reward_type

        if reward_type == 'gaussian':
            # Each arm has a true mean (randomly assigned)
            self.true_means = np.random.randn(k)
            self.std = 1.0  # Standard deviation for rewards
        elif reward_type == 'bernoulli':
            # Each arm has a probability of success
            self.probabilities = np.random.uniform(0.1, 0.9, k)

    def pull(self, action):
        """Pull an arm and receive a reward."""
        if self.reward_type == 'gaussian':
            return np.random.normal(self.true_means[action], self.std)
        else:
            return 1.0 if np.random.random() < self.probabilities[action] else 0.0

    def get_optimal_action(self):
        """Return the index of the best arm."""
        if self.reward_type == 'gaussian':
            return np.argmax(self.true_means)
        else:
            return np.argmax(self.probabilities)
''').font.size = Pt(9)

doc.add_heading('Key Points for Report', level=2)
bullets = doc.add_paragraph()
bullets.add_run('Document the following in your report:\n').bold = True
doc.add_paragraph('How rewards are generated (Gaussian vs Bernoulli)', style='List Bullet')
doc.add_paragraph('The parameters used (means, variances, probabilities)', style='List Bullet')
doc.add_paragraph('Why you chose your specific reward model', style='List Bullet')
doc.add_paragraph('The interaction cycle: action -> reward -> update', style='List Bullet')

# Part 2
doc.add_heading('Part 2: Reinforcement Learning Algorithms (25 marks)', level=1)

doc.add_heading('Algorithm 1: Epsilon-Greedy', level=2)
doc.add_paragraph(
    'The epsilon-greedy algorithm balances exploration and exploitation by selecting a random action '
    'with probability epsilon, and the best known action otherwise.'
)

doc.add_paragraph('Implementation:')
code2 = doc.add_paragraph()
code2.add_run('''
class EpsilonGreedy:
    def __init__(self, k, epsilon=0.1, alpha=0.1):
        """
        Args:
            k: Number of arms
            epsilon: Exploration probability
            alpha: Learning rate (step size)
        """
        self.k = k
        self.epsilon = epsilon
        self.alpha = alpha
        self.Q = np.zeros(k)  # Value estimates
        self.action_counts = np.zeros(k)

    def select_action(self):
        """Select action using epsilon-greedy policy."""
        if np.random.random() < self.epsilon:
            return np.random.randint(self.k)  # Explore
        else:
            return np.argmax(self.Q)  # Exploit

    def update(self, action, reward):
        """Update value estimate using incremental formula."""
        # Q(a) = Q(a) + alpha * (r - Q(a))
        self.Q[action] += self.alpha * (reward - self.Q[action])
        self.action_counts[action] += 1
''').font.size = Pt(9)

doc.add_heading('Algorithm 2: Softmax Action Selection', level=2)
doc.add_paragraph(
    'Softmax converts action values into selection probabilities using the Boltzmann distribution. '
    'The temperature parameter tau controls the degree of exploration.'
)

doc.add_paragraph('Implementation:')
code3 = doc.add_paragraph()
code3.add_run('''
class SoftmaxAgent:
    def __init__(self, k, tau=1.0, alpha=0.1):
        """
        Args:
            k: Number of arms
            tau: Temperature parameter (higher = more exploration)
            alpha: Learning rate
        """
        self.k = k
        self.tau = tau
        self.alpha = alpha
        self.Q = np.zeros(k)
        self.action_counts = np.zeros(k)

    def select_action(self):
        """Select action using softmax probabilities."""
        # P(a) = exp(Q(a)/tau) / sum(exp(Q(b)/tau))
        scaled_Q = self.Q / self.tau
        # Numerical stability: subtract max
        scaled_Q = scaled_Q - np.max(scaled_Q)
        exp_Q = np.exp(scaled_Q)
        probabilities = exp_Q / np.sum(exp_Q)
        return np.random.choice(self.k, p=probabilities)

    def update(self, action, reward):
        """Update value estimate."""
        self.Q[action] += self.alpha * (reward - self.Q[action])
        self.action_counts[action] += 1
''').font.size = Pt(9)

# Part 3
doc.add_heading('Part 3: Experimental Analysis (25 marks)', level=1)

doc.add_heading('Experiment 1: Epsilon Parameter Analysis', level=2)
doc.add_paragraph('Test epsilon-greedy with epsilon = 0.01, 0.1, 0.3')

doc.add_paragraph('Key metrics to track:', style='List Bullet')
doc.add_paragraph('Cumulative reward over time', style='List Bullet')
doc.add_paragraph('Average reward per step', style='List Bullet')
doc.add_paragraph('Percentage of optimal action selections', style='List Bullet')
doc.add_paragraph('Action selection frequency histogram', style='List Bullet')

doc.add_paragraph('Expected observations:')
exp_obs = doc.add_paragraph()
exp_obs.add_run('\nLow epsilon (0.01): ').bold = True
exp_obs.add_run('Slow initial learning, may get stuck on suboptimal arm, but high exploitation once learned.\n')
exp_obs.add_run('Medium epsilon (0.1): ').bold = True
exp_obs.add_run('Good balance, typically performs well overall.\n')
exp_obs.add_run('High epsilon (0.3): ').bold = True
exp_obs.add_run('Fast exploration, finds optimal arm quickly, but loses reward to excessive exploration.')

doc.add_heading('Experiment 2: Temperature Parameter Analysis', level=2)
doc.add_paragraph('Test softmax with tau = 0.1, 0.5, 1.0')

doc.add_paragraph('Expected observations:')
temp_obs = doc.add_paragraph()
temp_obs.add_run('\nLow temperature (0.1): ').bold = True
temp_obs.add_run('Near-greedy behaviour, high exploitation.\n')
temp_obs.add_run('Medium temperature (0.5): ').bold = True
temp_obs.add_run('Balanced exploration based on value differences.\n')
temp_obs.add_run('High temperature (1.0): ').bold = True
temp_obs.add_run('More uniform selection, higher exploration.')

doc.add_heading('Important: Multiple Runs', level=2)
warning = doc.add_paragraph()
warning.add_run('CRITICAL: ').bold = True
warning.add_run(
    'A single simulation run is NOT sufficient for reliable conclusions. '
    'RL algorithms are stochastic. You should:\n'
    '- Run each configuration multiple times (e.g., 100-1000 runs)\n'
    '- Report mean and standard deviation/confidence intervals\n'
    '- Use error bars or shaded regions in plots\n'
    '- Consider statistical tests for comparing algorithms'
)

doc.add_paragraph('Example experimental setup:')
code4 = doc.add_paragraph()
code4.add_run('''
def run_experiment(agent_class, params, n_steps=1000, n_runs=100):
    """Run multiple trials and aggregate results."""
    all_rewards = np.zeros((n_runs, n_steps))
    all_optimal = np.zeros((n_runs, n_steps))

    for run in range(n_runs):
        bandit = MultiArmedBandit(k=5)
        agent = agent_class(k=5, **params)
        optimal_action = bandit.get_optimal_action()

        for step in range(n_steps):
            action = agent.select_action()
            reward = bandit.pull(action)
            agent.update(action, reward)

            all_rewards[run, step] = reward
            all_optimal[run, step] = (action == optimal_action)

    return {
        'mean_reward': np.mean(all_rewards, axis=0),
        'std_reward': np.std(all_rewards, axis=0),
        'optimal_pct': np.mean(all_optimal, axis=0) * 100
    }
''').font.size = Pt(9)

# Part 4
doc.add_heading('Part 4: Non-Stationary Environment (10 marks)', level=1)

doc.add_paragraph(
    'Modify your bandit so reward distributions change over time. This tests whether algorithms '
    'can adapt to changing conditions.'
)

doc.add_heading('Implementation Approaches', level=2)
doc.add_paragraph('Option 1: Random Walk', style='List Bullet')
doc.add_paragraph('At each step, add small random noise to true means: mu += N(0, 0.01)', style='List Bullet 2')

doc.add_paragraph('Option 2: Periodic Shift', style='List Bullet')
doc.add_paragraph('Every N steps, rotate or shuffle the arm values', style='List Bullet 2')

doc.add_paragraph('Option 3: Gradual Drift', style='List Bullet')
doc.add_paragraph('Best arm slowly becomes worse while another improves', style='List Bullet 2')

doc.add_paragraph('Example implementation:')
code5 = doc.add_paragraph()
code5.add_run('''
class NonStationaryBandit(MultiArmedBandit):
    def __init__(self, k=5, drift_rate=0.01):
        super().__init__(k)
        self.drift_rate = drift_rate

    def pull(self, action):
        reward = super().pull(action)
        # Add random walk to true means
        self.true_means += np.random.normal(0, self.drift_rate, self.k)
        return reward
''').font.size = Pt(9)

doc.add_heading('Discussion Points', level=2)
doc.add_paragraph('Constant learning rate (alpha) vs sample-average: Why constant alpha helps in non-stationary settings', style='List Bullet')
doc.add_paragraph('Compare how epsilon-greedy and softmax adapt', style='List Bullet')
doc.add_paragraph('Consider using optimistic initial values or UCB for better adaptation', style='List Bullet')

# Part 5
doc.add_heading('Part 5: Reverse Engineering Behaviour (10 marks)', level=1)

doc.add_paragraph(
    'You are provided three datasets containing action-reward sequences from unknown agents. '
    'Your task is to identify what strategy generated each dataset.'
)

doc.add_heading('Analysis Approach', level=2)

doc.add_paragraph('Step 1: Exploratory Analysis', style='List Number')
doc.add_paragraph('- Calculate action frequency distribution for each dataset')
doc.add_paragraph('- Plot action selections over time')
doc.add_paragraph('- Compute average reward per action')

doc.add_paragraph('Step 2: Look for Learning Patterns', style='List Number')
doc.add_paragraph('- Does action preference change over time?')
doc.add_paragraph('- Is there convergence to a single action?')
doc.add_paragraph('- Compare early vs late behaviour')

doc.add_paragraph('Step 3: Model Fitting', style='List Number')
doc.add_paragraph('- Fit different RL models to the data')
doc.add_paragraph('- Use likelihood or least squares to find best parameters')
doc.add_paragraph('- Compare model fits')

doc.add_heading('Dataset Characteristics (Based on Provided Data)', level=2)

ds_a = doc.add_paragraph()
ds_a.add_run('Dataset A: ').bold = True
ds_a.add_run(
    'Shows initial exploration across all actions, then gradual convergence to action 1. '
    'This is consistent with epsilon-greedy behaviour with moderate epsilon (around 0.1). '
    'The agent learns but continues some exploration.'
)

ds_b = doc.add_paragraph()
ds_b.add_run('Dataset B: ').bold = True
ds_b.add_run(
    'Very strong preference for action 1 throughout (>80% of selections). '
    'This suggests either: (1) epsilon-greedy with very low epsilon (0.01), '
    'or (2) softmax with low temperature. The agent exploits heavily.'
)

ds_c = doc.add_paragraph()
ds_c.add_run('Dataset C: ').bold = True
ds_c.add_run(
    'Actions appear nearly uniformly distributed across all 5 actions. '
    'This is consistent with: (1) random action selection, '
    '(2) epsilon-greedy with high epsilon (>0.5), '
    'or (3) softmax with very high temperature. Check if there is any learning pattern.'
)

doc.add_paragraph('Analysis code example:')
code6 = doc.add_paragraph()
code6.add_run('''
import pandas as pd
import matplotlib.pyplot as plt

# Load and analyse dataset
df = pd.read_csv('dataset_A.csv')

# Action frequency
print("Action frequencies:")
print(df['action'].value_counts(normalize=True).sort_index())

# Average reward per action
print("\\nAverage reward per action:")
print(df.groupby('action')['reward'].mean())

# Plot action selections over time
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Rolling action selection
window = 50
for action in range(5):
    rolling_pct = (df['action'] == action).rolling(window).mean()
    axes[0,0].plot(rolling_pct, label=f'Action {action}')
axes[0,0].set_title('Action Selection Over Time')
axes[0,0].legend()

# Early vs late comparison
early = df.head(100)['action'].value_counts(normalize=True)
late = df.tail(100)['action'].value_counts(normalize=True)
# Plot comparison...
''').font.size = Pt(9)

# Part 6
doc.add_heading('Part 6: Discussion Questions (10 marks)', level=1)

doc.add_heading('Q1: Why might epsilon-greedy perform poorly in non-stationary environments?', level=2)
q1 = doc.add_paragraph()
q1.add_run('Answer Framework:\n').bold = True
q1.add_run(
    '- With sample-average updates, older observations have equal weight to recent ones\n'
    '- After many steps, new rewards barely change Q-values (1/n weighting)\n'
    '- The agent becomes "locked in" to previously good actions\n'
    '- When environment changes, adaptation is too slow\n'
    '- Solution: Use constant learning rate alpha to weight recent rewards more heavily'
)

doc.add_heading('Q2: How does the learning rate alpha influence learning behaviour?', level=2)
q2 = doc.add_paragraph()
q2.add_run('Answer Framework:\n').bold = True
q2.add_run(
    '- Alpha determines how much new information affects value estimates\n'
    '- High alpha (e.g., 0.5): Fast learning, high variance, good for non-stationary\n'
    '- Low alpha (e.g., 0.01): Slow learning, stable estimates, good for stationary\n'
    '- Alpha = 1/n (sample average): Converges to true mean, but slow adaptation\n'
    '- Trade-off between responsiveness and stability\n'
    '- In non-stationary environments, constant alpha is preferred'
)

doc.add_heading('Q3: Compare epsilon-greedy and softmax. When is each preferable?', level=2)
q3 = doc.add_paragraph()
q3.add_run('Answer Framework:\n').bold = True
q3.add_run(
    'Epsilon-greedy:\n'
    '- Simple to implement and understand\n'
    '- Random exploration ignores action value differences\n'
    '- Better when all non-optimal actions are equally bad\n'
    '- Easier parameter tuning (just epsilon)\n\n'
    'Softmax:\n'
    '- Exploration is value-weighted (prefers uncertain but promising actions)\n'
    '- More nuanced exploration strategy\n'
    '- Better when actions have varying degrees of quality\n'
    '- Temperature must be tuned carefully\n'
    '- Can be numerically unstable without care\n\n'
    'Preference depends on: action value distribution, need for interpretability, computational constraints'
)

doc.add_heading('Q4: How could RL models analyse human decision-making behaviour?', level=2)
q4 = doc.add_paragraph()
q4.add_run('Answer Framework:\n').bold = True
q4.add_run(
    '- Fit RL models to human choice data (like Part 5)\n'
    '- Estimate learning rate, exploration parameters from behaviour\n'
    '- Compare model predictions to actual choices\n'
    '- Applications:\n'
    '  * Clinical: Detect impaired learning in mental health conditions\n'
    '  * Consumer behaviour: Understand how people explore products\n'
    '  * Education: Model how students learn from feedback\n'
    '  * Neuroscience: Link computational parameters to brain activity\n'
    '- Model comparison can reveal individual differences in learning style'
)

# Marking tips
doc.add_heading('Tips for Maximising Marks', level=1)

doc.add_paragraph('Implementation (25 marks)', style='List Bullet')
doc.add_paragraph('Clean, well-documented code', style='List Bullet 2')
doc.add_paragraph('Correct mathematical implementation', style='List Bullet 2')
doc.add_paragraph('Modular design for easy experimentation', style='List Bullet 2')

doc.add_paragraph('Experimental Design (15 marks)', style='List Bullet')
doc.add_paragraph('Multiple runs with error bars/confidence intervals', style='List Bullet 2')
doc.add_paragraph('Systematic parameter sweeps', style='List Bullet 2')
doc.add_paragraph('Clear experimental methodology', style='List Bullet 2')

doc.add_paragraph('Analysis and Interpretation (20 marks)', style='List Bullet')
doc.add_paragraph('Go beyond describing results - explain WHY patterns occur', style='List Bullet 2')
doc.add_paragraph('Connect observations to theory', style='List Bullet 2')
doc.add_paragraph('Discuss limitations and potential improvements', style='List Bullet 2')

doc.add_paragraph('Conceptual Understanding (20 marks)', style='List Bullet')
doc.add_paragraph('Demonstrate understanding of exploration-exploitation trade-off', style='List Bullet 2')
doc.add_paragraph('Explain algorithm behaviour in theoretical terms', style='List Bullet 2')
doc.add_paragraph('Connect to broader RL concepts', style='List Bullet 2')

doc.add_paragraph('Presentation (10 marks)', style='List Bullet')
doc.add_paragraph('Clear, professional visualisations', style='List Bullet 2')
doc.add_paragraph('Well-structured report (5-8 pages)', style='List Bullet 2')
doc.add_paragraph('Proper figure captions and labels', style='List Bullet 2')

# Final checklist
doc.add_heading('Submission Checklist', level=1)
doc.add_paragraph('Report includes description of bandit environment', style='List Bullet')
doc.add_paragraph('Both algorithms (epsilon-greedy and softmax) implemented', style='List Bullet')
doc.add_paragraph('Experiments with multiple epsilon values (0.01, 0.1, 0.3)', style='List Bullet')
doc.add_paragraph('Experiments with multiple tau values (0.1, 0.5, 1.0)', style='List Bullet')
doc.add_paragraph('Results averaged over multiple runs', style='List Bullet')
doc.add_paragraph('Non-stationary environment implemented and tested', style='List Bullet')
doc.add_paragraph('All three datasets analysed for Part 5', style='List Bullet')
doc.add_paragraph('All four discussion questions answered', style='List Bullet')
doc.add_paragraph('Code is documented and reproducible', style='List Bullet')
doc.add_paragraph('Plots have titles, axis labels, and legends', style='List Bullet')

# Save
doc.save(r'D:\Final Year\Advanced ML\Assignment_Guide_RL.docx')
print("Document created successfully: Assignment_Guide_RL.docx")
