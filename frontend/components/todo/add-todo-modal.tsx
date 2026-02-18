import { useState } from 'react';
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { Modal } from '@/components/ui/modal';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';
import { apiService } from '@/lib/api';
import { Priority, Recurrence } from '@/lib/types';
import PrioritySelector from './priority-selector';
import TagInput from './tag-input';
import RecurringTaskConfig from './recurring-task-config';
import DueDatePicker from './due-date-picker';

// Define the Zod schema for validation
const addTodoSchema = z.object({
  title: z.string().min(1, 'Title is required'),
  description: z.string().optional(),
  priority: z.nativeEnum(Priority).optional().default(Priority.MEDIUM),
  tags: z.array(z.string()).optional(),
  dueDate: z.string().optional(), // Keep as string since we'll convert it in the form
  recurrence: z.nativeEnum(Recurrence).nullable().optional(),
});

// Define the form data type
type AddTodoFormData = z.infer<typeof addTodoSchema>;

interface AddTodoModalProps {
  onClose: () => void;
  onSuccess: () => void;
}

const AddTodoModal = ({ onClose, onSuccess }: AddTodoModalProps) => {
  const [loading, setLoading] = useState(false);

  // Set up the form with React Hook Form and Zod resolver
  const {
    register,
    handleSubmit,
    control,
    formState: { errors },
    reset,
  } = useForm<AddTodoFormData>({
    resolver: zodResolver(addTodoSchema),
    defaultValues: {
      title: '',
      description: '',
      priority: Priority.MEDIUM,
      tags: [],
      dueDate: '',
      recurrence: null,
    },
  });

  const onSubmit = async (data: AddTodoFormData) => {
    console.log('Form submitted with data:', data);
    setLoading(true);
    try {
      // Create the todo data object using the form values
      // The Controller components ensure these values are properly captured in the form data
      const todoData = {
        title: data.title,
        description: data.description,
        priority: data.priority,  // Use form value
        tags: data.tags || [],  // Use form value
        dueDate: data.dueDate ? new Date(data.dueDate) : undefined,  // Convert to Date object
        recurrence: data.recurrence,  // Use form value
      };

      console.log('Sending todoData to API:', todoData);

      // Call the API to create the todo
      const response = await apiService.tasks.create(todoData);

      console.log('API response:', response);

      if (response.success) {
        console.log('Todo created successfully');
        reset(); // Reset the form
        onSuccess(); // Call the success callback
      } else {
        console.error('Error creating todo:', response.error);
        alert(`Error creating todo: ${response.error || response.message}`);
      }
    } catch (error) {
      console.error('Error creating todo:', error);
      alert(`Error creating todo: ${error instanceof Error ? error.message : 'Unknown error'}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Modal
      isOpen={true}
      onClose={onClose}
      title="Add New Todo"
      size="md"
    >
      {/* Show validation errors if any */}
      {Object.keys(errors).length > 0 && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative mb-4" role="alert">
          <strong className="font-bold">Validation Errors: </strong>
          <ul className="mt-1 list-disc list-inside">
            {Object.entries(errors).map(([key, error]) => (
              <li key={key}>{key}: {(error as any)?.message}</li>
            ))}
          </ul>
        </div>
      )}
      <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
        <Input
          label="Title"
          type="text"
          placeholder="Enter todo title"
          {...register('title')}
          error={errors.title?.message}
          required
        />

        <Input
          label="Description"
          type="text"
          placeholder="Enter description (optional)"
          {...register('description')}
          error={errors.description?.message}
        />

        <Controller
          name="priority"
          control={control}
          render={({ field: { value, onChange } }) => (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Priority
              </label>
              <PrioritySelector value={value} onChange={onChange} />
            </div>
          )}
        />

        <Controller
          name="tags"
          control={control}
          render={({ field: { value, onChange } }) => (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Tags
              </label>
              <TagInput value={value || []} onChange={onChange} placeholder="Add tags..." />
            </div>
          )}
        />

        <Controller
          name="dueDate"
          control={control}
          render={({ field: { value, onChange } }) => (
            <DueDatePicker value={value ? new Date(value) : null} onChange={onChange} />
          )}
        />

        <Controller
          name="recurrence"
          control={control}
          render={({ field: { value, onChange } }) => (
            <RecurringTaskConfig value={value ?? null} onChange={onChange} />
          )}
        />

        <div className="flex justify-end space-x-3 pt-4">
          <Button
            type="button"
            variant="outline"
            onClick={onClose}
          >
            Cancel
          </Button>
          <Button
            type="submit"
            isLoading={loading}
          >
            Add Todo
          </Button>
        </div>
      </form>
    </Modal>
  );
};

export default AddTodoModal;